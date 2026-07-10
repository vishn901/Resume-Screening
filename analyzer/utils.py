import fitz  # PyMuPDF

# ---------------- PDF TEXT EXTRACTION ----------------
def extract_text_from_pdf(pdf_path):
    text = ""

    try:
        doc = fitz.open(pdf_path)

        for page in doc:
            page_text = page.get_text()
            if page_text:
                text += page_text

        doc.close()

    except Exception as e:
        print("PDF Extraction Error:", e)

    return text.strip()


# ---------------- SKILLS DATABASE ----------------
SKILLS_DB = [
    "python",
    "java",
    "c",
    "c++",
    "django",
    "flask",
    "html",
    "css",
    "javascript",
    "react",
    "nodejs",
    "sql",
    "mysql",
    "mongodb",
    "aws",
    "git",
    "github",
    "linux",
    "docker",
    "bootstrap",
    "pandas",
    "numpy",
    "tensorflow",
    "machine learning",
    "deep learning",
    "data analysis",
    "power bi",
    "excel"
]


# ---------------- SKILL DETECTION ----------------
def detect_skills(text):
    found_skills = []
    text = text.lower()

    for skill in SKILLS_DB:
        if skill in text:
            found_skills.append(skill)

    return found_skills


# ---------------- ATS SCORE ----------------
def calculate_ats_score(skills):
    score = len(skills) * 10

    if score > 100:
        score = 100

    return score