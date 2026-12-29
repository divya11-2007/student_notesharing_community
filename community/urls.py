from django.urls import path
from . import views

urlpatterns = [
    path("", views.discussion_list, name="discussion_list"),
    path("new/", views.create_discussion, name="create_discussion"),
    path("<int:pk>/comment/", views.add_comment, name="add_comment"),
]
