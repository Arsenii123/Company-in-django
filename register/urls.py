from django.urls import path
from register.views import *

urlpatterns = [
    path(' ', register, name='register'),
    path('info/', info, name='info'),
    path('logout/', logout_view, name='logout'),
    path('login/',login_view,name='login')
]