from django.urls import path

from .views import crud
from .api_views import CommentListCreateView

urlpatterns = [
    path("", crud, name="comments"),
    path("api/", CommentListCreateView.as_view(), name="comments-api"),
]