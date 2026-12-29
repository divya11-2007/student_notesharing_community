from django.urls import path
from . import views

urlpatterns = [
    path("", views.note_list, name="note_list"),
    path("upload/", views.upload_note, name="upload_note"),
    path("bookmarks/", views.my_bookmarks, name="my_bookmarks"),
    path("<int:pk>/", views.note_detail, name="note_detail"),
    path("<int:pk>/download/", views.download_note, name="download_note"),
    path("<int:pk>/bookmark/", views.toggle_bookmark, name="toggle_bookmark"),
    path("<int:pk>/review/", views.add_review, name="add_review"),
]
