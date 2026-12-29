from django.conf import settings
from django.db import models
from django.core.validators import FileExtensionValidator, MinValueValidator, MaxValueValidator

class Note(models.Model):
    DEPARTMENTS = [
        ("CSE", "Computer Science"), ("IT", "Information Technology"),
        ("ECE", "Electronics"), ("EEE", "Electrical"), ("MECH", "Mechanical"),
        ("CIVIL", "Civil"), ("OTHER", "Other"),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    subject = models.CharField(max_length=120)
    department = models.CharField(max_length=20, choices=DEPARTMENTS)
    semester = models.PositiveSmallIntegerField()
    file = models.FileField(upload_to="notes/", validators=[FileExtensionValidator(["pdf"])])
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="uploaded_notes")
    created_at = models.DateTimeField(auto_now_add=True)
    downloads = models.PositiveIntegerField(default=0)
    is_approved = models.BooleanField(default=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

class Bookmark(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    note = models.ForeignKey(Note, on_delete=models.CASCADE, related_name="bookmarks")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "note"], name="unique_note_bookmark")]

class Review(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    note = models.ForeignKey(Note, on_delete=models.CASCADE, related_name="reviews")
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "note"], name="unique_note_review")]
