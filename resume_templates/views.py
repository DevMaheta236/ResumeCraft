from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from resume_details.models import Resume

from .models import ResumeTemplate

# Create your views here.

def template_selection(request, resume_id=None):

    resume = None

    # 🔹 If resume_id exists → editing existing resume
    if resume_id:
        resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    templates = ResumeTemplate.objects.filter(is_active=True)

    headshot = request.GET.get('headshot')
    graphics = request.GET.get('graphics')
    columns = request.GET.get('columns')

    if headshot:
        templates = templates.filter(headshot=headshot)

    if graphics:
        templates = templates.filter(graphics=graphics)

    if columns:
        templates = templates.filter(columns=columns)

    total_templates = templates.count()

    # 🔥 Template Selected
    if request.method == "POST":

        if not request.user.is_authenticated:
            return redirect("login")

        template_id = request.POST.get("template_id")
        selected_template = get_object_or_404(
            ResumeTemplate,
            id=template_id,
            is_active=True
        )

        # CASE 1: Changing template
        if resume:
            resume.template = selected_template
            resume.save()
            return redirect("resume_preview", resume_id=resume.id)

        # CASE 2: Creating new resume
        else:
            new_resume = Resume.objects.create(
                user=request.user,
                template=selected_template
            )
            return redirect("resume_header", resume_id=new_resume.id)

    return render(request, 'template_selection.html', {
        'templates': templates,
        'total_templates': total_templates,
        'selected_headshot': headshot,
        'selected_graphics': graphics,
        'selected_columns': columns,
        'resume': resume,
    })


