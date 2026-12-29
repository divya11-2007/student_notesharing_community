from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import DiscussionForm, CommentForm
from .models import Discussion

def discussion_list(request):
    discussions = Discussion.objects.select_related("created_by").all()
    return render(request, "community/discussion_list.html", {"discussions": discussions})

@login_required
def create_discussion(request):
    form = DiscussionForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        discussion = form.save(commit=False)
        discussion.created_by = request.user
        discussion.save()
        return redirect("discussion_list")
    return render(request, "community/discussion_form.html", {"form": form})

@login_required
@require_POST
def add_comment(request, pk):
    discussion = get_object_or_404(Discussion, pk=pk)
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.discussion = discussion
        comment.created_by = request.user
        comment.save()
        messages.success(request, "Comment added.")
    return redirect("discussion_list")
