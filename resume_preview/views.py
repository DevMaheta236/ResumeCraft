from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.template.loader import render_to_string
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from resume_templates.models import ResumeTemplate
from resume_details.models import Resume,PersonalInfo, Experience, Education, Skill, Summary, AdditionalDetails



# Create your views here.
@login_required
def resume_preview(request, resume_id):
    resume = get_object_or_404(
        Resume,
        id=resume_id,
        user=request.user
    )


    # collect all resume data
    personal_info = PersonalInfo.objects.filter(resume=resume).first()
    experiences = Experience.objects.filter(resume=resume)
    educations = Education.objects.filter(resume=resume)
    skills = Skill.objects.filter(resume=resume)
    summary = Summary.objects.filter(resume=resume).first()
    additional = AdditionalDetails.objects.filter(resume=resume).first()

    # VERY IMPORTANT LINE
    template_file = f"resume_templates/{resume.template.template_file}.html"

    image_url = None

    if personal_info and personal_info.image:
        image_url = request.build_absolute_uri(personal_info.image.url)

    return render(request, template_file, {
        'resume': resume,
        'personal_info': personal_info,
        'experiences': experiences,
        'educations': educations,
        'skills': skills,
        'summary': summary,
        'additional': additional,
        'image_url': image_url,
    })

@login_required
def download_resume_pdf(request, resume_id):

    resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    personal_info = PersonalInfo.objects.filter(resume=resume).first()
    experiences = Experience.objects.filter(resume=resume)
    educations = Education.objects.filter(resume=resume)
    skills = Skill.objects.filter(resume=resume)
    summary = Summary.objects.filter(resume=resume).first()
    additional = AdditionalDetails.objects.filter(resume=resume).first()

    image_url = None

    if personal_info and personal_info.image:
        image_url = request.build_absolute_uri(personal_info.image.url)

    # Render preview HTML
    html_string = render_to_string(
        f"resume_templates/{resume.template.template_file}.html",
        {
            "request": request,
            'resume': resume,
            'personal_info': personal_info,
            'experiences': experiences,
            'educations': educations,
            'skills': skills,
            'summary': summary,
            'additional': additional,
            'image_url':image_url
        }
    )
    soup = BeautifulSoup(html_string, 'html.parser')
    resume_container = soup.find(id="resume-container")
    resume_head = soup.find("head")
    html_content = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            {resume_head}
        </head>
        <body>
            {resume_container}
        </body>
        </html>
    """

    # Generate PDF with Playwright (Chromium)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_content(
            html_content,
            wait_until="networkidle"
        )
        page.emulate_media(media="screen")
        pdf_bytes = page.pdf(format="A4", print_background=True)
        browser.close()

    # Send PDF response
    response = HttpResponse(pdf_bytes, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{personal_info.first_name} {personal_info.last_name}_Resume.pdf"'
    return response