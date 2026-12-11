from django.db import models
from django.urls import reverse


class Project(models.Model):
    class Status(models.TextChoices):
        PLANNED = "planned", "Плануємо"
        IN_PROGRESS = "in_progress", "В роботі"
        DONE = "done", "Завершено"

    title = models.CharField(max_length=200, verbose_name="Назва")
    slug = models.SlugField(
        max_length=220,
        unique=True,
        allow_unicode=True,
        verbose_name="Slug (адреса сторінки)",
    )
    short_description = models.CharField(
        max_length=255, verbose_name="Короткий опис (для картки)"
    )
    description = models.TextField(verbose_name="Повний опис")
    image = models.ImageField(
        upload_to="projects/%Y/%m/", verbose_name="Зображення"
    )
    client = models.CharField(max_length=150, blank=True, verbose_name="Замовник")
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DONE,
        verbose_name="Статус",
    )
    start_date = models.DateField(null=True, blank=True, verbose_name="Дата початку")
    end_date = models.DateField(null=True, blank=True, verbose_name="Дата завершення")
    url = models.URLField(blank=True, verbose_name="Посилання на проект")
    is_featured = models.BooleanField(default=False, verbose_name="Показувати на головній")
    is_published = models.BooleanField(default=True, verbose_name="Опубліковано")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Створено")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Оновлено")

    class Meta:
        verbose_name = "Проект"
        verbose_name_plural = "Проекти"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

