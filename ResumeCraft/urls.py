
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

from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('loading/', views.loading, name='loading'),
    path('resume_guide/', views.resume_guide, name='resume_guide'),
    path('my_resumes/', views.my_resumes, name='my_resumes'),
    path('delete_resume/<int:resume_id>/', views.delete_resume, name='delete_resume'),
    path('accounts/', include('accounts.urls')),
    path('resume-templates/', include('resume_templates.urls')),
    path('resume-details/', include('resume_details.urls')),
    path('resume-preview/', include('resume_preview.urls')),
    path('about/', views.about_us, name='about_us'),
    path('contact/', include('contact.urls')),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
