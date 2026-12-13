from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect

from resume_details.models import Resume


def home(request):
    return render(request,"website/index.html")

def loading(request):
    return render(request,"loading.html")

def resume_guide(request):
    return render(request,"website/resume_guide.html")

def about_us(request):
    return render(request, "website/about_us.html")

@login_required
def my_resumes(request):
    resumes = Resume.objects.filter(user=request.user).order_by("-updated_at")
    return render(request, "website/my_resumes.html",{'resumes':resumes})

@login_required
def delete_resume(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    resume.delete()
    messages.success(request, "Resume Deleted Successfully")
    return redirect("my_resumes")