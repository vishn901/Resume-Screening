from django.db import models

class Resume(models.Model):

    resume_file = models.FileField(
        upload_to='resumes/'
    )

    extracted_text = models.TextField(
        blank=True,
        null=True
    )
    skills = models.TextField(
        blank=True,
        null=True   
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

   