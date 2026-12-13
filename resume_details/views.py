from django.shortcuts import redirect, render, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from resume_templates.models import ResumeTemplate
from .models import Resume, PersonalInfo, Experience, Education, Skill, Summary, AdditionalDetails
from .forms import PersonalInfoForm, ExperienceForm, EducationForm, SkillForm, SummaryForm, AdditionalDetailsForm

@login_required
def resume_header(request, resume_id):

    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    is_edit = request.GET.get("edit") == "true"

    show_image = False
    if resume.template and resume.template.headshot == 'with_photo':
        show_image = True

    # fetch existing data (if any)
    personal_info = PersonalInfo.objects.filter(resume=resume).first()

    if request.method == "POST":
        form = PersonalInfoForm(
            request.POST,
            request.FILES,
            instance=personal_info
        )

        if form.is_valid():
            obj = form.save(commit=False)

            # combine country code + phone
            country_code = form.cleaned_data.get('country_code')
            phone = form.cleaned_data.get('phone')
            obj.phone = f"{country_code} {phone}"


            obj.resume = resume
            if not show_image:
                obj.image = None

            obj.save()

            messages.success(
                request,
                "Personal Information Saved Successfully."
            )

            return redirect('resume_experience', resume.id)

    else:
        form = PersonalInfoForm(instance=personal_info)

    return render(request, 'resume_header.html', {
        'resume': resume,
        'form': form,
        'personal_info': personal_info,
        'is_edit': is_edit
    })

@login_required
def resume_experience(request, resume_id):

    resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    experiences = resume.experiences.all()

    if request.method == "POST":

        if 'continue' in request.POST:
            return redirect('resume_education', resume.id)

        # Add experience
        form = ExperienceForm(request.POST)
        if form.is_valid():
            experience = form.save(commit=False)
            experience.resume = resume
            experience.save()

            messages.success(
                request,
                "Experience added successfully."
            )

            return redirect('resume_experience', resume.id)

    else:
        form = ExperienceForm()

    return render(request, 'resume_experience.html', {
        'resume': resume,
        'form': form,
        'experiences': experiences,
    })

@login_required
def delete_experience(request, resume_id, exp_id):

    resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    experience = get_object_or_404(
        Experience,
        id=exp_id,
        resume=resume
    )

    if request.method == "POST":
        experience.delete()
        messages.success(request, "Experience Deleted Successfully.")

    return redirect('resume_experience', resume.id)

@login_required
def edit_experience(request, resume_id, exp_id):

    resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    experience = get_object_or_404(
        Experience,
        id=exp_id,
        resume=resume
    )

    if request.method == "POST":

        if 'continue' in request.POST:
            return redirect('resume_education', resume.id)

        form = ExperienceForm(request.POST, instance=experience)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Experience updated successfully."
            )
            return redirect('resume_experience', resume.id)

    else:
        form = ExperienceForm(instance=experience)

    experiences = resume.experiences.all()

    return render(request, 'resume_experience.html', {
        'resume': resume,
        'form': form,
        'experiences': experiences,
        'edit_mode': True,
        'editing_exp_id': experience.id
    })


@login_required
def resume_education(request, resume_id):

    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    educations = resume.educations.all()

    if request.method == "POST":

        if 'continue' in request.POST:
            return redirect('resume_skills', resume.id)

        # Add Education
        form = EducationForm(request.POST)

        if form.is_valid():
            education = form.save(commit=False)
            education.resume = resume
            education.save()
            messages.success(request, "Education added successfully.")
            return redirect('resume_education', resume.id)

    else:
        form = EducationForm()

    return render(request, 'resume_education.html', {
        'resume': resume,
        'form': form,
        'educations': educations
    })

@login_required
def edit_education(request, resume_id, edu_id):

    resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    education = get_object_or_404(
        Education,
        id=edu_id,
        resume=resume
    )

    if request.method == "POST":

        if 'continue' in request.POST:
            return redirect('resume_skills', resume.id)

        form = EducationForm(request.POST, instance=education)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Education updated successfully."
            )
            return redirect('resume_education', resume.id)

    else:
        form = EducationForm(instance=education)

    educations = resume.educations.all()

    return render(request, 'resume_education.html', {
        'resume': resume,
        'form': form,
        'educations': educations,
        'edit_mode': True,
        'editing_edu_id': education.id
    })


@login_required
def delete_education(request, resume_id,edu_id):
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    education = get_object_or_404(
        Education,
        id=edu_id,
        resume=resume
    )

    if request.method == "POST":
        education.delete()
        messages.success(request, "Education Deleted Successfully.")

    return redirect('resume_education', resume.id)


@login_required
def resume_skills(request, resume_id):


    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    skills = resume.skills.all()
    form = SkillForm()

    if request.method == "POST":

        if 'continue' in request.POST:
            return redirect('resume_summary', resume.id)


        elif 'delete_skill' in request.POST:
            skill_id = request.POST.get('skill_id')
            Skill.objects.filter(id=skill_id, resume=resume).delete()
            messages.success(request, "Skill deleted Successfully")

            return redirect('resume_skills', resume.id)

        elif 'add_skill' in request.POST:

            # Add Skill
            form = SkillForm(request.POST)

            if form.is_valid():
                skill = form.save(commit=False)
                skill.resume = resume
                skill.save()
                messages.success(request, "Skill added successfully.")
                return redirect('resume_skills', resume.id)


    return render(request, 'resume_skills.html', {
        'resume': resume,
        'form': form,
        'skills': skills
    })


@login_required
def resume_summary(request, resume_id):

    resume = get_object_or_404(Resume, id=resume_id, user=request.user)


    summary = Summary.objects.filter(resume=resume).first()
    form = SummaryForm(instance=summary)

    if request.method == "POST":
        form = SummaryForm(request.POST, instance=summary)

        if form.is_valid():
            summary_obj = form.save(commit=False)
            summary_obj.resume = resume
            summary_obj.save()

            messages.success(request, "Summary saved successfully")
            return redirect('resume_additional_details', resume.id)

    return render(request, 'resume_summary.html', {
        'resume': resume,
        'form': form,
        'summary':summary
    })

@login_required
def resume_additional_details(request, resume_id):

    resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    details = AdditionalDetails.objects.filter(resume=resume).first()
    form = AdditionalDetailsForm(instance=details)

    if request.method == "POST":
        form = AdditionalDetailsForm(request.POST, instance=details)

        if form.is_valid():
            obj = form.save(commit=False)
            obj.resume = resume
            obj.save()

            return redirect('resume_preview', resume.id)


    return render(request, 'resume_additional_details.html', {
        'resume': resume,
        'form': form,
        'details': details
    })


