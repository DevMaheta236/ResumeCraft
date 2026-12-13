from django.contrib import admin
from .models import ResumeTemplate

@admin.register(ResumeTemplate)
class ResumeTemplateAdmin(admin.ModelAdmin):
    list_display = ('name', 'template_file','headshot', 'graphics', 'columns', 'is_active')
    list_filter = ('headshot', 'graphics', 'columns')
