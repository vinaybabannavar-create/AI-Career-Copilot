# python3 -m venv venv
# .\venv\Scripts\Activate.ps1

from flask import Flask, render_template, request, redirect, session
from db import Base, SessionLocal, engine
import models
import PyPDF2
import docx
import json
from ai import analyse_resume


app = Flask(__name__)
app.secret_key = "secret123"  # Replace with a secure secret

Base.metadata.create_all(bind=engine)


@app.route("/")
def home():
    if "user_id" in session:
        return redirect("/dashboard")

    return redirect("/login")


# ---- SIGN UP ----
@app.route("/signup", methods=["GET", "POST"])
def signup():

    db = SessionLocal()

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        existing_user = db.query(models.User).filter_by(
            email=email
        ).first()

        if existing_user:
            return "User already exists. Please log in."

        user = models.User(
            email=email,
            password=password
        )

        db.add(user)
        db.commit()

        return redirect("/login")

    return render_template("signup.html")


# ---- LOGIN ----
@app.route("/login", methods=["GET", "POST"])
def login():

    db = SessionLocal()

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        user = db.query(models.User).filter_by(
            email=email,
            password=password
        ).first()

        if user:

            session["user_id"] = user.id

            return redirect("/dashboard")

        else:
            return "Invalid credentials. Please try again."

    return render_template("login.html")


# ---------------- DASHBOARD ----------------
@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():

    if "user_id" not in session:
        return redirect("/login")

    db = SessionLocal()

    try:
        # Get logged-in user
        user = db.query(models.User).filter(
            models.User.id == session["user_id"]
        ).first()

        if not user:
            session.clear()
            return redirect("/login")

        user_email = user.email

        result = None
        resume_text = ""

        if request.method == "POST":

            user_goal = request.form.get("role")

            # Get pasted resume text
            resume_text = request.form.get("resume_text", "").strip()

            # Get uploaded file
            file = request.files.get("resume")

            # ---------------- FILE HANDLING ----------------

            if file and file.filename:

                if file.filename.lower().endswith(".pdf"):

                    try:
                        pdf_reader = PyPDF2.PdfReader(file)

                        text = ""

                        for page in pdf_reader.pages:
                            page_text = page.extract_text()

                            if page_text:
                                text += page_text + "\n"

                        resume_text = text.strip()

                    except Exception as e:
                        result = {
                            "error": f"Error reading PDF: {str(e)}"
                        }

                elif file.filename.lower().endswith(".docx"):

                    try:
                        doc = docx.Document(file)

                        text = ""

                        for para in doc.paragraphs:
                            text += para.text + "\n"

                        resume_text = text.strip()

                    except Exception as e:
                        result = {
                            "error": f"Error reading DOCX: {str(e)}"
                        }

                else:
                    result = {
                        "error": "Only PDF and DOCX files are supported."
                    }

            # ---------------- AI ANALYSIS ----------------

            if resume_text and user_goal:

                try:

                    result = analyse_resume(
                        resume_text,
                        user_goal
                    )

                    # ---------------- SAVE REPORT ----------------

                    report = models.Report(
                        user_id=user.id,
                        resume_text=resume_text,
                        result=json.dumps(result)
                    )

                    db.add(report)
                    db.commit()

                except Exception as e:

                    db.rollback()

                    result = {
                        "error": f"AI error: {str(e)}"
                    }

            elif not resume_text:

                result = {
                    "error": "Please paste your resume or upload a PDF/DOCX file."
                }

            elif not user_goal:

                result = {
                    "error": "Please enter the role you are applying for."
                }

        return render_template(
            "dashboard.html",
            user=user_email,
            result=result
        )

    finally:
        db.close()

        # Analyze resume
        if resume_text and user_goal:

            try:

                result = analyse_resume(
                    resume_text,
                    user_goal
                )

                # Save report to database
                report = models.Report(
                    user_id=user.id,
                    resume_text=resume_text,
                    result=json.dumps(result)
                )

                db.add(report)
                db.commit()

            except Exception as e:

                result = {
                    "error": f"AI error: {str(e)}"
                }

    db.close()

    return render_template(
        "dashboard.html",
        user=user.email,
        result=result
    )


# ---- HISTORY ----
@app.route("/history")
def history():

    if "user_id" not in session:
        return redirect("/login")

    db = SessionLocal()

    user = db.query(models.User).filter_by(
        id=session["user_id"]
    ).first()

    reports = db.query(models.Report).filter_by(
        user_id=user.id
    ).all()

    # JSON string -> Python dictionary
    parsed_reports = []

    for r in reports:

        try:
            parsed_result = json.loads(r.result)

        except Exception:
            parsed_result = {}

        parsed_reports.append({
            "resume": r.resume_text,
            "result": parsed_result
        })

    db.close()

    return render_template(
        "history.html",
        reports=parsed_reports
    )


# ---- LOGOUT ----
@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)