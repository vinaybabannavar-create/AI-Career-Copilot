# 🚀 AI Career Copilot

> An AI-powered career assistant that analyzes resumes against a target job role and generates personalized skills, skill gaps, learning roadmaps, and interview questions.

---

## 📌 Project Overview

**AI Career Copilot** is a full-stack Python web application built with **Flask**, **SQLAlchemy**, **TiDB Cloud**, and **Google Gemini**.

The application is designed for job seekers who want to understand how well their resume matches a particular role.

A user can:

- Create an account
- Log in securely through the application session
- Upload a resume in **PDF** or **DOCX** format
- Select/type the target job role
- Extract resume text automatically
- Send the resume and target role to Google Gemini
- Receive an AI-generated career analysis
- View relevant skills
- View missing skills
- Get a personalized roadmap
- Get interview questions
- Save analysis results to the database
- View previous analyses in History
- Log out of the application

---

# ✨ Features

## 👤 Authentication

- User signup
- User login
- Session-based authentication
- Protected dashboard
- Logout
- Duplicate-email checking

## 📄 Resume Processing

Supports:

- PDF resumes using `PyPDF2`
- DOCX resumes using `python-docx`

The application extracts the text before sending it to the AI layer.

## 🤖 AI Resume Analysis

Google Gemini analyzes the resume according to the user's target role.

The AI returns:

```json
{
    "skills": [],
    "missing_skills": [],
    "roadmap": [],
    "interview_questions": []
}
```

The analysis is role-specific, so the result can change depending on whether the user targets a Python Developer, Backend Developer, AI Engineer, GenAI role, etc.

## 🗄️ Database

The application uses:

- SQLAlchemy ORM
- TiDB Cloud
- MySQL-compatible connection

Two main tables are used:

```text
users
reports
```

## 📚 History

Every successful resume analysis can be stored in the database and displayed later through the History page.

## 🎨 UI

The frontend uses:

- HTML
- Jinja2 templates
- CSS
- Responsive layouts
- Modern card-based interface
- Shared base template

---

# 🏗️ Architecture

The application follows a simple layered architecture:

```text
                         ┌─────────────────────┐
                         │       Browser       │
                         │  HTML + CSS + Forms │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │       Flask        │
                         │      app.py        │
                         └───────┬─────┬──────┘
                                 │     │
                    ┌────────────┘     └─────────────┐
                    ▼                                ▼
          ┌──────────────────┐             ┌──────────────────┐
          │ Resume Processor │             │   Authentication  │
          │ PDF / DOCX       │             │   Session + DB    │
          └────────┬─────────┘             └────────┬─────────┘
                   │                                │
                   └──────────────┬─────────────────┘
                                  ▼
                         ┌──────────────────┐
                         │      ai.py       │
                         │  Gemini Service  │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │  Google Gemini   │
                         │      Model       │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │ JSON AI Result   │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │   SQLAlchemy     │
                         │      ORM         │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │   TiDB Cloud     │
                         │  users/reports   │
                         └──────────────────┘
```

---

# 🔄 Application Flow

## 1. User opens the application

```text
Browser
   ↓
/
   ↓
Check session
   ↓
Logged in? ── Yes ──→ /dashboard
   │
   No
   ↓
/login
```

---

## 2. Signup Flow

```text
/signup
   ↓
User enters email + password
   ↓
POST /signup
   ↓
Check users table
   ↓
Existing user?
   ├── Yes → Show "User already exists"
   └── No
        ↓
     Create User
        ↓
     Commit to TiDB
        ↓
     Redirect /login
```

---

## 3. Login Flow

```text
/login
   ↓
Email + password
   ↓
POST /login
   ↓
Query users table
   ↓
Valid credentials?
   ├── No → Invalid credentials
   └── Yes
        ↓
session["user_id"] = user.id
        ↓
/dashboard
```

---

# 📄 Resume Analysis Flow

```text
Dashboard
   ↓
User selects target role
   ↓
User uploads PDF/DOCX
   ↓
POST /dashboard
   ↓
Detect file type
   ├── PDF  → PyPDF2
   └── DOCX → python-docx
   ↓
Extract resume text
   ↓
analyse_resume(resume_text, user_goal)
   ↓
ai.py
   ↓
Google Gemini
   ↓
AI JSON response
   ↓
Parse JSON
   ↓
Display result
   ↓
Save report to database
```

---

# 🧠 AI Layer

The AI layer is isolated in:

```text
ai.py
```

This keeps AI-related logic separate from Flask route logic.

Conceptually:

```python
def analyse_resume(resume_text, user_goal):
    ...
```

The function receives:

```text
resume_text
user_goal
```

and returns:

```text
skills
missing_skills
roadmap
interview_questions
```

If Gemini returns an error, the application returns an error object instead of crashing the entire request.

---

# 🗃️ Database Architecture

## Users Table

```text
users
├── id
├── email
└── password
```

Relationship:

```text
User
 │
 └──────< Reports
```

---

## Reports Table

```text
reports
├── id
├── user_id
├── resume_text
└── result
```

`user_id` is a foreign key referencing:

```text
users.id
```

This allows multiple resume analyses to belong to one user.

---

# 📁 Project Structure

Recommended project structure:

```text
ai_career_copilot_project/
│
├── app.py
├── ai.py
├── db.py
├── models.py
├── create_tables.py
├── .env
├── .gitignore
├── ca.pem
├── requirements.txt
├── README.md
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── signup.html
│   ├── dashboard.html
│   └── history.html
│
├── static/
│   └── style.css
│
└── venv/
```

> Do **not** upload `venv/`, `.env`, or private database credentials to GitHub.

---

# 🧩 File Responsibilities

## `app.py`

Main Flask application.

Responsible for:

- Flask initialization
- Routes
- Signup
- Login
- Dashboard
- Resume upload
- Resume extraction
- Calling AI analysis
- Saving reports
- History
- Logout
- Sessions

---

## `ai.py`

AI integration layer.

Responsible for:

- Creating the Gemini client
- Building the analysis prompt
- Sending the prompt to Gemini
- Reading the response
- Parsing JSON
- Returning structured results

---

## `db.py`

Database configuration.

Responsible for:

- SQLAlchemy engine
- Database connection
- SSL configuration
- Session factory
- Declarative Base

---

## `models.py`

Database models.

Contains:

```python
User
Report
```

---

## `create_tables.py`

Creates database tables from SQLAlchemy models.

Run:

```powershell
python create_tables.py
```

Expected output:

```text
✅ Tables created successfully!
```

---

## `templates/base.html`

Shared HTML layout.

Contains:

- Navigation
- Main content block
- Footer
- CSS connection

Other pages extend it using:

```jinja2
{% extends "base.html" %}
```

---

## `templates/login.html`

Login page.

Contains:

- Email input
- Password input
- Login button
- Signup link

---

## `templates/signup.html`

Registration page.

Contains:

- Email input
- Password input
- Signup button
- Login link

---

## `templates/dashboard.html`

Main resume analyzer interface.

Contains:

- Welcome message
- Resume upload
- Target role
- Analyze button
- Skills
- Missing skills
- Roadmap
- Interview questions

---

## `templates/history.html`

Displays previous analyses stored for the logged-in user.

---

## `static/style.css`

Global stylesheet used by the application.

---

# 🔐 Environment Variables

The Gemini API key should **not** be written directly inside source code.

Create:

```text
.env
```

Example:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Then load the environment variable in Python.

A common setup is:

```python
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
```

Your `.env` file should be ignored by Git.

---

# ⚠️ Important Security

Never commit these to GitHub:

```text
.env
API keys
Database passwords
Database connection strings containing passwords
Private SSL certificates
venv/
```

Recommended `.gitignore`:

```gitignore
venv/
.env
__pycache__/
*.pyc
*.pyo
*.pyd
.idea/
.vscode/
```

If a secret has already been pushed to GitHub, rotate/revoke it immediately.

---

# 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web framework |
| Jinja2 | HTML templating |
| SQLAlchemy | ORM |
| TiDB Cloud | Database |
| PyMySQL / MySQL driver | Database connectivity |
| PyPDF2 | PDF text extraction |
| python-docx | DOCX text extraction |
| Google Gemini | AI resume analysis |
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| JavaScript | Optional frontend interactions |
| Git | Version control |
| GitHub | Source-code hosting |

---

# 📦 Installation

## 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project:

```bash
cd ai_career_copilot_project
```

---

# 🐍 2. Create Virtual Environment

Windows PowerShell:

```powershell
python -m venv venv
```

Activate:

```powershell
.\venv\Scripts\Activate.ps1
```

You should see:

```text
(venv)
```

before your terminal prompt.

---

# 📥 3. Install Dependencies

Install the required packages:

```powershell
pip install flask sqlalchemy pymysql PyPDF2 python-docx google-genai python-dotenv
```

Or, if `requirements.txt` exists:

```powershell
pip install -r requirements.txt
```

---

# 📋 4. Create `requirements.txt`

Example:

```text
Flask
SQLAlchemy
PyMySQL
PyPDF2
python-docx
google-genai
python-dotenv
```

You can generate the installed package list with:

```powershell
pip freeze > requirements.txt
```

---

# 🗄️ 5. Configure Database

Configure your TiDB Cloud connection in:

```text
db.py
```

Keep database credentials private.

If your TiDB connection requires SSL, keep the CA certificate available locally and do not expose private credentials in GitHub.

---

# 🔑 6. Configure Gemini

Create:

```text
.env
```

Add:

```env
GEMINI_API_KEY=your_key_here
```

Then make sure your Python code loads it.

Example:

```python
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
```

---

# 🏗️ 7. Create Database Tables

Run:

```powershell
python create_tables.py
```

Expected:

```text
✅ Tables created successfully!
```

---

# ▶️ 8. Run Flask

Run:

```powershell
python app.py
```

You should see something similar to:

```text
* Running on http://127.0.0.1:5000
```

Open:

```text
http://127.0.0.1:5000
```

---

# 🔗 Routes

| Route | Method | Purpose |
|---|---|---|
| `/` | GET | Home / redirect |
| `/signup` | GET, POST | Create account |
| `/login` | GET, POST | Login |
| `/dashboard` | GET, POST | Resume analysis |
| `/history` | GET | Previous reports |
| `/logout` | GET | Logout |

---

# 🔒 Session Flow

The application uses:

```python
session["user_id"] = user.id
```

Protected pages check:

```python
if "user_id" not in session:
    return redirect("/login")
```

Logout should clear the session:

```python
session.clear()
return redirect("/login")
```

This keeps the authentication key consistent throughout the application.

---

# 📊 Example AI Result

For a Python Backend Developer target:

```json
{
    "skills": [
        "Python",
        "Flask",
        "SQL",
        "REST APIs"
    ],
    "missing_skills": [
        "Docker",
        "Testing",
        "Authentication"
    ],
    "roadmap": [
        "Improve Flask API development",
        "Learn authentication and authorization",
        "Build REST API projects",
        "Learn Docker fundamentals"
    ],
    "interview_questions": [
        "What is the difference between Flask and Django?",
        "How does REST API authentication work?",
        "How would you optimize a SQL query?"
    ]
}
```

The actual result depends on the resume and target role.

---

# 🧪 Testing Checklist

Before pushing the project to GitHub, test:

## Authentication

- [ ] Signup page opens
- [ ] New account can be created
- [ ] Duplicate email is rejected
- [ ] Login works
- [ ] Wrong password is rejected
- [ ] Dashboard is protected
- [ ] Logout works
- [ ] After logout, dashboard redirects to login

## Resume

- [ ] PDF upload works
- [ ] DOCX upload works
- [ ] Invalid file is handled
- [ ] Resume text is extracted
- [ ] Target role is received

## AI

- [ ] Gemini API key is loaded
- [ ] AI request succeeds
- [ ] JSON response is parsed
- [ ] Skills are displayed
- [ ] Missing skills are displayed
- [ ] Roadmap is displayed
- [ ] Interview questions are displayed
- [ ] AI errors are displayed clearly

## Database

- [ ] Tables are created
- [ ] Users are stored
- [ ] Reports are stored
- [ ] Reports belong to the correct user
- [ ] History shows only the logged-in user's reports

## UI

- [ ] Login navigation works
- [ ] Signup navigation works
- [ ] Dashboard navigation works
- [ ] History navigation works
- [ ] Logout navigation works
- [ ] CSS loads correctly
- [ ] Mobile layout works

---

# 🐛 Common Problems

## `ModuleNotFoundError: No module named 'flask'`

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Then:

```powershell
pip install flask
```

---

## `ModuleNotFoundError: No module named 'MySQLdb'`

Use a MySQL-compatible driver such as PyMySQL and make sure your SQLAlchemy connection URL uses the appropriate driver.

---

## Gemini API key error

If you see an error about missing credentials:

Check:

```text
.env
```

and confirm:

```env
GEMINI_API_KEY=...
```

Also make sure the application loads `.env`.

Restart Flask after changing environment variables.

---

## PDF extraction error

Check that:

- The uploaded file is actually a PDF
- The PDF contains selectable text

Scanned image-only PDFs may require OCR.

---

## DOCX import error

Install the correct package:

```powershell
pip uninstall docx
pip install python-docx
```

The Python import remains:

```python
import docx
```

---

# 🚀 Future Improvements

Possible future versions can include:

- Password hashing with Werkzeug
- Email verification
- Password reset
- User profiles
- Job description upload
- Resume vs Job Description matching
- ATS score
- Resume improvement suggestions
- AI-generated resume bullets
- Cover-letter generation
- Job recommendations
- Interview simulation
- Mock interview chatbot
- Skill progress tracking
- Personalized learning resources
- Multiple resume versions
- PDF report export
- Admin dashboard
- API layer
- Production deployment
- Docker
- Automated testing
- CI/CD
- Rate limiting
- Better secret management

---

# 🧠 Learning Outcomes

This project demonstrates practical experience with:

- Python
- Flask
- Routing
- HTTP GET/POST
- HTML forms
- Jinja2
- Sessions
- File uploads
- PDF processing
- DOCX processing
- REST-style application design
- SQLAlchemy ORM
- Relational databases
- Foreign keys
- Cloud databases
- API integration
- Prompt engineering
- JSON parsing
- Error handling
- Git/GitHub
- Environment variables
- Virtual environments
- Full-stack application architecture

---

# 🎯 Why This Project?

Traditional resume checkers often provide generic feedback.

AI Career Copilot is designed around the user's **specific career goal**.

For example:

```text
Resume + Python Developer
          ↓
Python-focused analysis
```

while:

```text
Resume + GenAI Engineer
          ↓
GenAI-focused analysis
```

This makes the analysis more personalized and useful for career preparation.

---

# 📸 Suggested GitHub Screenshots

For a strong GitHub README, add screenshots of:

1. Login page
2. Signup page
3. Dashboard
4. Resume upload section
5. AI analysis result
6. History page
7. Database tables

Example:

```markdown
## 📸 Screenshots

### Login
![Login](screenshots/login.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### AI Analysis
![Analysis](screenshots/analysis.png)

### History
![History](screenshots/history.png)
```

---

# 🔮 Project Roadmap

```text
Phase 1
├── Flask setup
├── Authentication
└── Database

Phase 2
├── Resume upload
├── PDF extraction
└── DOCX extraction

Phase 3
├── Gemini integration
├── Prompt engineering
└── JSON analysis

Phase 4
├── Report storage
├── History
└── User-specific reports

Phase 5
├── Modern UI
├── Responsive design
└── UX improvements

Phase 6
├── ATS scoring
├── Job matching
├── Interview simulator
└── Career recommendations
```

---

# 👨‍💻 Author

## Vinay Babannavar

AI Career Copilot is a Python + Flask + Google Gemini project designed to assist job seekers with AI-powered career preparation.

---

# ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.

---

## 📜 License

This project is intended for learning and development purposes.
