
"""
URL configuration for ResumeCraft project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from . import views

urlpatterns = [
    path('resume/<int:resume_id>/header/', views.resume_header, name='resume_header'),
    path('resume/<int:resume_id>/experience/', views.resume_experience, name='resume_experience'),
    path('resume/<int:resume_id>/experience/<int:exp_id>/delete/',views.delete_experience,name='delete_experience'),
    path('resume/<int:resume_id>/experience/<int:exp_id>/edit/',views.edit_experience,name='edit_experience'),
    path('education/<int:resume_id>/', views.resume_education, name='resume_education'),
    path('resume/<int:resume_id>/education/<int:edu_id>/edit/',views.edit_education,name='edit_education'),
    path('education/<int:resume_id>/delete/<int:edu_id>/', views.delete_education, name='delete_education'),
    path('resume/<int:resume_id>/skills/', views.resume_skills, name='resume_skills'),
    path('resume/<int:resume_id>/summary/',views.resume_summary,name='resume_summary'),
    path(  'resume/<int:resume_id>/additional-details/',views.resume_additional_details,name='resume_additional_details'),
]
