from rest_framework import generics

from .models import Comment
from .serializers import CommentSerializer


class CommentListCreateView(generics.ListCreateAPIView):
    serializer_class = CommentSerializer

    def get_queryset(self):
        return (
            Comment.objects
            .filter(is_published=True)
            .select_related("category")
            .order_by("-created_at")
        )