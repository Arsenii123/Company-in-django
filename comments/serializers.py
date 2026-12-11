from rest_framework import serializers

from .models import Comment


class CommentSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(
        source="category.name", read_only=True, default=None
    )

    class Meta:
        model = Comment
        fields = [
            "id",
            "name",
            "email",
            "description",
            "rating",
            "category",        # id категории при создании (необязательно)
            "category_name",   # название категории, только для чтения
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]