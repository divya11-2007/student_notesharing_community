from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Avg
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import NoteForm, ReviewForm
from .models import Note, Bookmark, Review

def home(request):
    latest_notes = Note.objects.filter(is_approved=True)[:6]
    return render(request, "home.html", {"latest_notes": latest_notes})

def note_list(request):
    qs = Note.objects.filter(is_approved=True)
    q = request.GET.get("q", "").strip()
    department = request.GET.get("department", "")
    semester = request.GET.get("semester", "")
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(subject__icontains=q) | Q(description__icontains=q))
    if department:
        qs = qs.filter(department=department)
    if semester.isdigit():
        qs = qs.filter(semester=int(semester))
    return render(request, "notes/note_list.html", {"notes": qs, "q": q, "department": department, "semester": semester})

@login_required
def upload_note(request):
    form = NoteForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        note = form.save(commit=False)
        note.uploaded_by = request.user
        note.save()
        messages.success(request, "Your note was uploaded.")
        return redirect("note_detail", pk=note.pk)
    return render(request, "notes/upload.html", {"form": form})

def note_detail(request, pk):
    note = get_object_or_404(Note, pk=pk, is_approved=True)
    bookmarked = request.user.is_authenticated and Bookmark.objects.filter(user=request.user, note=note).exists()
    review_form = ReviewForm()
    reviews = note.reviews.select_related("user")
    average = reviews.aggregate(avg=Avg("rating"))["avg"]
    return render(request, "notes/note_detail.html", {
        "note": note, "bookmarked": bookmarked, "review_form": review_form,
        "reviews": reviews, "average": average,
    })

@login_required
@require_POST
def download_note(request, pk):
    note = get_object_or_404(Note, pk=pk, is_approved=True)
    note.downloads += 1
    note.save(update_fields=["downloads"])
    try:
        return FileResponse(note.file.open("rb"), as_attachment=True, filename=note.file.name.split("/")[-1])
    except FileNotFoundError:
        raise Http404("The file could not be found.")

@login_required
@require_POST
def toggle_bookmark(request, pk):
    note = get_object_or_404(Note, pk=pk, is_approved=True)
    bookmark, created = Bookmark.objects.get_or_create(user=request.user, note=note)
    if not created:
        bookmark.delete()
    return redirect("note_detail", pk=pk)

@login_required
@require_POST
def add_review(request, pk):
    note = get_object_or_404(Note, pk=pk, is_approved=True)
    form = ReviewForm(request.POST)
    if form.is_valid():
        Review.objects.update_or_create(
            user=request.user, note=note,
            defaults={"rating": form.cleaned_data["rating"], "comment": form.cleaned_data["comment"]},
        )
        messages.success(request, "Your review has been saved.")
    else:
        messages.error(request, "Please provide a rating from 1 to 5.")
    return redirect("note_detail", pk=pk)

@login_required
def my_bookmarks(request):
    notes = Note.objects.filter(bookmarks__user=request.user)
    return render(request, "notes/bookmarks.html", {"notes": notes})
