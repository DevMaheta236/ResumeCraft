from django.contrib.auth.models import User
from django.db import models

class ResumeTemplate(models.Model):

    PHOTO_CHOICES = [
        ('with_photo', 'With Photo'),
        ('without_photo', 'Without Photo'),
    ]

    GRAPHICS_CHOICES = [
        ('with_graphics', 'With Graphics'),
        ('without_graphics', 'Without Graphics'),
    ]

    COLUMN_CHOICES = [
        ('one_column', '1 Column'),
        ('two_column', '2 Column'),
    ]

    name = models.CharField(max_length=100)
    template_image = models.ImageField(upload_to='resume_images/')
    template_file = models.CharField(max_length=50,blank=True,help_text="Example: template_1")

    headshot = models.CharField(max_length=20, choices=PHOTO_CHOICES)
    graphics = models.CharField(max_length=20, choices=GRAPHICS_CHOICES)
    columns = models.CharField(max_length=20, choices=COLUMN_CHOICES)

    is_recommended = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name