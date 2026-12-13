from django.core.validators import RegexValidator
from django.db import models
from django.contrib.auth.models import User

from resume_templates.models import ResumeTemplate


class Resume(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    template = models.ForeignKey(ResumeTemplate, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} Resume"

class PersonalInfo(models.Model):
    COUNTRY_CHOICES = [
        ('India', 'India'),
        ('United States', 'United States'),
        ('United Kingdom', 'United Kingdom'),
        ('Australia', 'Australia'),
        ('United Arab Emirates', 'United Arab Emirates'),
    ]

    resume = models.OneToOneField(Resume, on_delete=models.CASCADE, related_name='personal_info')

    image = models.ImageField(upload_to='user_images/', blank=True, null=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    city = models.CharField(max_length=30)
    country = models.CharField(max_length=30, choices=COUNTRY_CHOICES)
    pincode = models.CharField(max_length=6)
    phone = models.CharField(max_length=15)
    email = models.EmailField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Experience(models.Model):

    MONTH_CHOICES = [
        ('January', 'January'),
        ('February', 'February'),
        ('March', 'March'),
        ('April', 'April'),
        ('May', 'May'),
        ('June', 'June'),
        ('July', 'July'),
        ('August', 'August'),
        ('September', 'September'),
        ('October', 'October'),
        ('November', 'November'),
        ('December', 'December'),
    ]

    YEAR_CHOICES = [(year, year) for year in range(1990, 2031)]


    COUNTRY_CHOICES = [
        ('India', 'India'),
        ('United States', 'United States'),
        ('United Kingdom', 'United Kingdom'),
        ('Australia', 'Australia'),
        ('United Arab Emirates', 'United Arab Emirates'),
    ]

    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        related_name='experiences'
    )

    job_title = models.CharField(max_length=50)
    employer = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    country = models.CharField(max_length=30, choices=COUNTRY_CHOICES)
    job_summary = models.TextField(blank=True,null=True)

    start_month = models.CharField(
        max_length=15,
        choices=MONTH_CHOICES
    )

    start_year = models.IntegerField(
        choices=YEAR_CHOICES
    )

    end_month = models.CharField(
        max_length=15,
        choices=MONTH_CHOICES,
        blank=True,
        null=True
    )

    end_year = models.IntegerField(
        choices=YEAR_CHOICES,
        blank=True,
        null=True
    )

    currently_working = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.job_title} at {self.employer}"


class Education(models.Model):
        DEGREE_CHOICES = [
            ('High School', 'High School'),
            ('Diploma', 'Diploma'),
            ('Bachelor', 'Bachelor'),
            ('Master', 'Master'),
            ('PhD', 'PhD'),
        ]
        MONTH_CHOICES = [
            ('January', 'January'),
            ('February', 'February'),
            ('March', 'March'),
            ('April', 'April'),
            ('May', 'May'),
            ('June', 'June'),
            ('July', 'July'),
            ('August', 'August'),
            ('September', 'September'),
            ('October', 'October'),
            ('November', 'November'),
            ('December', 'December'),
        ]

        YEAR_CHOICES = [(year, year) for year in range(1990, 2031)]

        resume = models.ForeignKey(
            Resume,
            on_delete=models.CASCADE,
            related_name='educations'
        )

        school_name = models.CharField(max_length=50)
        school_location = models.CharField(max_length=50)

        degree = models.CharField(
            max_length=50,
            choices=DEGREE_CHOICES
        )

        field_of_study = models.CharField(max_length=50)

        graduation_month = models.CharField(max_length=15,choices=MONTH_CHOICES, blank=True, null=True)
        graduation_year = models.IntegerField(
            choices=YEAR_CHOICES,
            blank=True,
            null=True,
        )

        currently_enrolled = models.BooleanField(default=False)
        details = models.TextField(blank=True, null=True)

        def __str__(self):
            return f"{self.degree} - {self.school_name}"


class Skill(models.Model):
    LEVEL_CHOICES = [
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
        ('Expert', 'Expert'),
    ]

    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        related_name='skills'
    )

    name = models.CharField(max_length=50)
    level = models.CharField(
        max_length=30,
        choices=LEVEL_CHOICES,
    )

    def __str__(self):
        return self.name


class Summary(models.Model):
    resume = models.OneToOneField(
        Resume,
        on_delete=models.CASCADE,
        related_name='summary'
    )

    content = models.TextField(max_length=500)

    def __str__(self):
        return f"Summary for Resume {self.resume.id}"


class AdditionalDetails(models.Model):
    resume = models.OneToOneField(
        Resume,
        on_delete=models.CASCADE,
        related_name='additional_details'
    )

    languages = models.CharField(
        max_length=50,
        blank=True,
    )

    hobbies = models.CharField(
        max_length=50,
        blank=True,
    )

    certifications = models.TextField(
        blank=True,
    )

    def __str__(self):
        return f"Additional Details for Resume {self.resume.id}"