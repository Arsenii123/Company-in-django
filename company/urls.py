from django.urls import path
from .views import *
from django.urls import path, include
from django.contrib import admin
from django.conf.urls.static import static
from django.conf import settings
urlpatterns = [
    path('', index, name='index'),
    path('news/', include('news.urls')),
    path('managment/',include('managment.urls')),
    path('about_company/',include('about_company.urls')),
    path('contacts/',include('contacts.urls')),
    path('comments/',include('comments.urls')),
    path('register/',include('register.urls')),
    path('project/',include("projects.urls")),
    path("admin/", admin.site.urls), 
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
