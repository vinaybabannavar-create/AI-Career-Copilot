from google import genai
from dotenv import load_dotenv
import json
import os
import time

load_dotenv()

client = genai.Client(
    api_key=os.environ.get("GEMINI_API_KEY")
)


def analyse_resume(resume_text, user_goal):

    prompt = f"""
You are a senior hiring manager.

Evaluate the resume based on the user's goal.

User goal: "{user_goal}"

STRICT RULES:
- Extract only relevant skills for this goal.
- Remove irrelevant tools.
- Identify real skill gaps.
- Make the output different based on the user's goal.
- Return valid JSON only.

Return exactly this structure:

{{
    "skills": [],
    "missing_skills": [],
    "roadmap": [],
    "interview_questions": []
}}

RESUME:
{resume_text}
"""

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.7-flash",
                contents=prompt
            )

            content = response.text.strip()

            content = content.replace("```json", "")
            content = content.replace("```", "")
            content = content.strip()

            start = content.find("{")
            end = content.rfind("}") + 1

            if start == -1 or end == 0:
                raise ValueError("Gemini did not return valid JSON")

            return json.loads(content[start:end])

        except Exception as e:

            if "503" in str(e) or "UNAVAILABLE" in str(e):
                if attempt < 2:
                    time.sleep(2 ** attempt)
                    continue

            return {
                "skills": [],
                "missing_skills": [],
                "roadmap": [],
                "interview_questions": [],
                "error": str(e)
            }