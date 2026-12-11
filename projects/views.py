from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from .models import Project


def project_list(request):
    projects_qs = Project.objects.filter(is_published=True)
    paginator = Paginator(projects_qs, 6)  # проектов на странице
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(request, "projects.html", {
        "title": "Наші проекти",
        "page_obj": page_obj,
    })


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug, is_published=True)
    return render(request, "project_detail.html", {
        "title": project.title,
        "project": project,
    })