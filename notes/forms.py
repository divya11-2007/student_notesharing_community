from django import forms
from .models import Note, Review

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ["title", "description", "subject", "department", "semester", "file"]
        widgets = {"description": forms.Textarea(attrs={"rows": 3})}

    def clean_file(self):
        uploaded = self.cleaned_data["file"]
        if uploaded.size > 10 * 1024 * 1024:
            raise forms.ValidationError("PDF must be 10 MB or smaller.")
        if uploaded.content_type not in ("application/pdf", "application/x-pdf", "application/octet-stream"):
            raise forms.ValidationError("Please upload a PDF file.")
        return uploaded

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["rating", "comment"]
