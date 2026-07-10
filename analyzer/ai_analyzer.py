import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def analyze_resume(resume_text):
    print("TEXT SENT TO AI:")
    print(resume_text)

    if not resume_text or len(resume_text.strip()) < 30:
        return "Resume text could not be extracted properly."

    prompt = f"""
You are a professional ATS Resume Analyzer.

Analyze the following resume and provide:

1. ATS Score out of 100
2. Strengths
3. Missing Skills
4. Suggestions for Improvement

Resume:
{resume_text}
"""

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error while analyzing resume: {str(e)}"