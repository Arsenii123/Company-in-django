from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Name")
    slug = models.SlugField(unique=True, allow_unicode=True, verbose_name="Slug")
    description = models.TextField(blank=True, verbose_name="Description")
    is_active = models.BooleanField(default=True, verbose_name="Active")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")


    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Comment(models.Model):
    name = models.CharField(max_length=100, verbose_name="Name")
    email = models.EmailField(blank=True, verbose_name="Email")
    description = models.TextField(verbose_name="Message")
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        verbose_name="Rating",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="comments",
        verbose_name="Category",
    )
    is_published = models.BooleanField(default=True, verbose_name="Published")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")
    session_key = models.CharField(max_length=40, blank=True, default="", editable=False)

    class Meta:
        verbose_name = "Comment"
        verbose_name_plural = "Comments"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.rating}/5)"


class Answer(models.Model):
    comment = models.ForeignKey(
        Comment,
        on_delete=models.CASCADE,
        related_name="answers",
        verbose_name="Comment",
    )
    name = models.CharField(max_length=100, verbose_name="Name")
    description = models.TextField(verbose_name="Message")
    is_published = models.BooleanField(default=True, verbose_name="Published")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")
    session_key = models.CharField(max_length=40, blank=True, default="", editable=False)

    class Meta:
        verbose_name = "Answer"
        verbose_name_plural = "Answers"
        ordering = ["created_at"]

    def __str__(self):
        return f"Answer by {self.name}"


class Reaction(models.Model):
    comment = models.ForeignKey(
        Comment, on_delete=models.CASCADE, related_name="reactions"
    )
    session_key = models.CharField(max_length=40)
    is_helpful = models.BooleanField(default=True, verbose_name="Helpful")
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["comment", "session_key"],
                name="one_reaction_per_session",
            )
        ]

    def __str__(self):
        return f"Reaction to #{self.comment_id}"


class Report(models.Model):
    REASONS = [
        ("spam", "Спам"),
        ("abuse", "Образи"),
        ("fake", "Фейковий відгук"),
        ("other", "Інше"),
    ]

    comment = models.ForeignKey(
        Comment,
        on_delete=models.CASCADE,
        related_name="reports",
        verbose_name="Comment",
    )
    reason = models.CharField(
        max_length=10, choices=REASONS, default="other", verbose_name="Reason"
    )
    details = models.TextField(blank=True, verbose_name="Details")
    is_resolved = models.BooleanField(default=False, verbose_name="Resolved")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        verbose_name = "Report"
        verbose_name_plural = "Reports"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Report on #{self.comment_id}: {self.get_reason_display()}"