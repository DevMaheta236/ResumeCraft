from django.urls import path
from . import views

urlpatterns = [
    path( 'resume/<int:resume_id>/preview/',views.resume_preview,name='resume_preview'),
    path('resume/<int:resume_id>/download/', views.download_resume_pdf, name='download_resume_pdf'),
]