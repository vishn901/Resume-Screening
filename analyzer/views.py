import re
from django.shortcuts import render
from .forms import ResumeForm
from .utils import extract_text_from_pdf
from .ai_analyzer import analyze_resume


def home(request):
    return render(request, "home.html")


def upload_resume(request):

    if request.method == "POST":

        form = ResumeForm(request.POST, request.FILES)

        if form.is_valid():

            resume = form.save()

            text = extract_text_from_pdf(
                resume.resume_file.path
            )

            ai_result = analyze_resume(text)

            # Extract ATS score from AI response
            match = re.search(r'(\d+)/100', ai_result)

            if match:
                ats_score = int(match.group(1))
            else:
                ats_score = 0

            print("ATS Score:", ats_score)
            print("AI Result:")
            print(ai_result)

            return render(
                request,
                "result.html",
                {
                    "ai_result": ai_result,
                    "text": text,
                    "ats_score": ats_score
                }
            )

    else:
        form = ResumeForm()

    return render(
        request,
        "upload.html",
        {
            "form": form
        }
    )