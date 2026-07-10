from analyzer.ai_analyzer import analyze_resume

resume_text = """
Vishnu Vardhan

Email: vishnu@gmail.com

Education:
B.Tech Information Technology

Skills:
Python, Django, HTML, CSS, JavaScript, SQL, GitHub

Projects:
AI Resume Analyzer
Gender Detection System

Internship:
Python Developer Intern

Certifications:
Python Programming Certificate
"""

result = analyze_resume(resume_text)

print(result)