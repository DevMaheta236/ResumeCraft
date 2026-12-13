from django.contrib import admin
from .models import Resume, PersonalInfo, Experience, Education, Skill, Summary, AdditionalDetails


# Register your models here.

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('id', 'user','template', 'created_at','updated_at')
    readonly_fields = [field.name for field in Resume._meta.fields]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(PersonalInfo)
class PersonalInfoAdmin(admin.ModelAdmin):
    list_display = ('resume','first_name','last_name','city','country','phone','email')
    readonly_fields = [field.name for field in PersonalInfo._meta.fields]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('resume','job_title','employer','city','country','start_year','currently_working', 'end_year')
    readonly_fields = [field.name for field in Experience._meta.fields]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('resume','school_name', 'school_location', 'degree', 'field_of_study','currently_enrolled','graduation_month','graduation_year')
    readonly_fields = [field.name for field in Education._meta.fields]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Skill)
class ResumeSkill(admin.ModelAdmin):
    list_display = ('resume','name', 'level')
    readonly_fields = [field.name for field in Skill._meta.fields]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(Summary)
class ResumeSummary(admin.ModelAdmin):
    list_display = ('resume','content',)
    readonly_fields = [field.name for field in Summary._meta.fields]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(AdditionalDetails)
class ResumeAdditionalDetails(admin.ModelAdmin):
    list_display = ('resume','languages', 'hobbies','certifications')
    readonly_fields = [field.name for field in AdditionalDetails._meta.fields]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False