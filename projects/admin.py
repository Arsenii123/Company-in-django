from django.contrib import admin

from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "client", "is_featured", "is_published", "created_at")
    list_filter = ("status", "is_featured", "is_published")
    search_fields = ("title", "short_description", "client")
    prepopulated_fields = {"slug": ("title",)}