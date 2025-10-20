from django.urls import path, re_path
from django.views.generic import RedirectView
from . import views

urlpatterns = [
    # Handle both /attendance and /attendance/
    re_path(r'^$', views.mark_attendance, name='mark_attendance'),
    
    # Handle both /attendance/register and /attendance/register/
    re_path(r'^register/?$', views.add_student, name='add_student'),
]