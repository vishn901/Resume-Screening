from analyzer.ai_analyzer import analyze_resume

resume_text = """
Python
Django
HTML
CSS
Git
"""

result = analyze_resume(resume_text)

print(result)