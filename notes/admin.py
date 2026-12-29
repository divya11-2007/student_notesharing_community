from django.contrib import admin
from .models import Note, Bookmark, Review

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ("title", "subject", "department", "semester", "uploaded_by", "is_approved", "downloads")
    list_filter = ("department", "semester", "is_approved")
    search_fields = ("title", "subject", "description")
    actions = ["approve_notes"]

    @admin.action(description="Approve selected notes")
    def approve_notes(self, request, queryset):
        queryset.update(is_approved=True)

admin.site.register(Bookmark)
admin.site.register(Review)
