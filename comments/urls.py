from django.urls import path
from . import views
from .api_views import comments_list, comments_create   # ← вот этот импорт

urlpatterns = [
    path('', views.crud, name='comments'),

    # API
    path('api/comments/', comments_list, name='api_comments_list'),
    path('api/comments/create/', comments_create, name='api_comments_create'),
]