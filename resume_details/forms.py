import re

from django import forms
from .models import PersonalInfo, Experience, Education, Skill, Summary, AdditionalDetails



class PersonalInfoForm(forms.ModelForm):

    # NOT a model field (only for UI)
    country_code = forms.ChoiceField(
        choices=[
            ('+91', '🇮🇳 +91'),
            ('+1', '🇺🇸 +1'),
            ('+44', '🇬🇧 +44'),
            ('+61', '🇦🇺 +61'),
            ('+971', '🇦🇪 +971'),
        ],
        required=False,
        widget=forms.Select(attrs={
            'class': 'form-select border-dark',
            'style': 'max-width:110px'
        })
    )

    class Meta:
        model = PersonalInfo
        fields = [
            'image',
            'first_name',
            'last_name',
            'city',
            'country',
            'pincode',
            'phone',
            'email',
        ]

        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control border-dark', 'placeholder': 'Divya'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control border-dark', 'placeholder': 'Agarwal'}),
            'city': forms.TextInput(attrs={'class': 'form-control border-dark', 'placeholder':'New Delhi'}),
            'country': forms.Select(attrs={'class': 'form-select border-dark'}),
            'pincode': forms.TextInput(attrs={'class': 'form-control border-dark', 'placeholder': '363001'}),
            'phone': forms.TextInput(attrs={'class': 'form-control border-dark', 'placeholder': '9005545321'}),
            'email': forms.EmailInput(attrs={'class': 'form-control border-dark', 'placeholder': 'divya@sample.in'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control border-dark'}),
        }

    def clean_first_name(self):
        first_name = self.cleaned_data.get('first_name')
        if not re.match(r'^[A-Za-z]+$', first_name):
                raise forms.ValidationError("First name should contain only alphabets without any spaces.")
        return first_name

    def clean_last_name(self):
        last_name = self.cleaned_data.get('last_name')
        if not re.match(r'^[A-Za-z]+$', last_name):
                raise forms.ValidationError("Surname name should contain only alphabets without any spaces.")
        return last_name

    def clean_city(self):
        city = self.cleaned_data.get('city')
        if not re.match(r'^[A-Za-z ]+$', city):
            raise forms.ValidationError("City name should contain only alphabets.")
        return city

    def clean_pincode(self):
        pincode = self.cleaned_data.get('pincode')
        if pincode and len(pincode) != 6:
            raise forms.ValidationError("Pincode must be exactly 6 digits")
        if not re.match(r'^\d{6}$',pincode):
            raise forms.ValidationError("Enter a Valid Pincode.")
        return pincode


    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if phone and len(phone) != 10:
            raise forms.ValidationError("Phone Number must be exactly 10 digits")
        if not re.match(r'^\+?[0-9]{10}$', phone):
            raise forms.ValidationError("Enter a Valid Phone Number")
        return phone


    def __init__(self, *args, **kwargs):
        show_image = kwargs.pop('show_image', True)
        super().__init__(*args, **kwargs)

        if not show_image:
            self.fields.pop('image')


class ExperienceForm(forms.ModelForm):

    class Meta:
        model = Experience
        fields = ['job_title','employer','city','country','start_month','start_year','end_month','end_year','currently_working','job_summary']

        widgets = {
            'job_title': forms.TextInput(attrs={
                'class': 'form-control border-dark',
                'placeholder': 'Retail Sales Associate',
                'required': True
            }),
            'employer': forms.TextInput(attrs={
                'class': 'form-control border-dark',
                'placeholder': 'ZARA',
                'required': True
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-control border-dark',
                'placeholder': 'New Delhi',
                'required': True
            }),
            'country': forms.Select(attrs={
                'class': 'form-control border-dark',
                'placeholder': 'India',
                'required': True
            }),
            'start_month': forms.Select(attrs={'class': 'form-select border-dark'}),
            'start_year': forms.Select(attrs={'class': 'form-select border-dark'}),
            'end_month': forms.Select(attrs={'class': 'form-select border-dark', 'id': 'end_month'}),
            'end_year': forms.Select(attrs={'class': 'form-select border-dark', 'id': 'end_year'}),
            'currently_working': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
                'id': 'currently_working',
            }),
            'job_summary': forms.Textarea(attrs={
                'class': 'form-control border-dark',
                'rows': 3,
                'cols': 10,
                'placeholder': 'Describe your role, responsibilities, and achievements...'
            }),
        }

    def clean_job_title(self):
        job_title = self.cleaned_data.get('job_title')
        if not re.match(r'^[A-Za-z ]+$', job_title):
            raise forms.ValidationError("Job title should contain only alphabets.")
        return job_title

    def clean_employer(self):
        employer = self.cleaned_data.get('employer')
        if not re.match(r'^[A-Za-z ]+$', employer):
            raise forms.ValidationError("Employer should contain only alphabets.")
        return employer

    def clean_city(self):
        city = self.cleaned_data.get('city')
        if not re.match(r'^[A-Za-z ]+$', city):
            raise forms.ValidationError("City should contain only alphabets.")
        return city

    def clean(self):
        cleaned_data = super().clean()

        currently_working = cleaned_data.get('currently_working')
        end_month = cleaned_data.get('end_month')
        end_year = cleaned_data.get('end_year')

        # If NOT currently working → end date is mandatory
        if not currently_working:
            if not end_month:
                self.add_error('end_month', 'End month is required if you are not currently working here.')

            if not end_year:
                self.add_error('end_year', 'End year is required if you are not currently working here.')

        return cleaned_data


# Education Form
class EducationForm(forms.ModelForm):


        class Meta:
            model = Education
            fields = [
                'school_name',
                'school_location',
                'degree',
                'field_of_study',
                'graduation_month',
                'graduation_year',
                'currently_enrolled',
                'details'
            ]

            widgets = {
                'school_name': forms.TextInput(attrs={
                    'class': 'form-control border-dark',
                    'placeholder': 'Oxford Software Institute'
                }),
                'school_location': forms.TextInput(attrs={
                    'class': 'form-control border-dark',
                    'placeholder': 'New Delhi, India'
                }),
                'degree': forms.Select(attrs={
                    'class': 'form-select border-dark'
                }),
                'field_of_study': forms.TextInput(attrs={
                    'class': 'form-control border-dark',
                    'placeholder': 'Financial Accounting'
                }),
                'graduation_month': forms.Select(attrs={'class': 'form-select border-dark',   'id': 'grad_month'}),
                'graduation_year': forms.Select(attrs={'class': 'form-select border-dark',   'id': 'grad_year'}),
                'currently_enrolled': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
                'id': 'currently_enrolled'
                 }),
                'details': forms.Textarea(attrs={
                    'class': 'form-control border-dark',
                    'rows': 3,
                    'placeholder': 'Honors, projects, achievements...'
                }),
            }

        def clean_school_name(self):
            school_name = self.cleaned_data.get('school_name')
            if not re.match(r'^[A-Za-z ]+$', school_name):
                raise forms.ValidationError("School/College name should contain only alphabets.")
            return school_name

        def clean_field_of_study(self):
            field_of_study = self.cleaned_data.get('field_of_study')
            if not re.match(r'^[A-Za-z ]+$', field_of_study):
                raise forms.ValidationError("Field of study should contain only alphabets.")
            return field_of_study

        def clean_school_location(self):
            school_location = self.cleaned_data.get('school_location')
            if not re.match(r'^[A-Za-z ,]+$', school_location):
                raise forms.ValidationError("School/College Location should contain only alphabets and Comma.")
            return school_location

        def clean(self):
            cleaned_data = super().clean()

            currently_enrolled = cleaned_data.get('currently_enrolled')
            graduation_month = cleaned_data.get('graduation_month')
            graduation_year = cleaned_data.get('graduation_year')

            # If NOT currently working → end date is mandatory
            if not currently_enrolled:
                if not graduation_month:
                    self.add_error('graduation_month', 'Graduation month is required if you are not currently enrolled.')

                if not graduation_year:
                    self.add_error('graduation_year', 'Graduation year is required if you are not currently enrolled.')

            return cleaned_data



class SkillForm(forms.ModelForm):

    class Meta:
        model = Skill
        fields = ['name', 'level']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control border-dark',
                'placeholder': 'e.g. Python'
            }),
            'level': forms.Select(attrs={
                'class': 'form-select border-dark'
            }),
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if len(name) < 2:
            raise forms.ValidationError("Skill name is too short")
        if not re.match(r'^[A-Za-z ]+$', name):
            raise forms.ValidationError("Skill name should contain only alphabets.")
        return name


class SummaryForm(forms.ModelForm):

    class Meta:
        model = Summary
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control border-dark',
                'rows': 6,
                'placeholder': 'Briefly describe your professional background, skills, and career goals...'
            }),
        }

    def clean_content(self):
        content = self.cleaned_data.get('content')

        if len(content) < 50:
            raise forms.ValidationError(
                "Summary should be at least 50 characters long."
            )

        return content



class AdditionalDetailsForm(forms.ModelForm):

    class Meta:
        model = AdditionalDetails
        fields = ['languages','hobbies','certifications']
        widgets = {
            'languages': forms.TextInput(attrs={
                'class': 'form-control border-dark',
                'placeholder': 'English, Hindi, Gujarati'
            }),
            'hobbies': forms.TextInput(attrs={
                'class': 'form-control border-dark',
                'placeholder': 'Reading, Coding, Sports'
            }),
            'certifications': forms.Textarea(attrs={
                'class': 'form-control border-dark',
                'rows': 3,
                'placeholder': 'Certifications or courses(Separated by Comma)'
            }),
        }