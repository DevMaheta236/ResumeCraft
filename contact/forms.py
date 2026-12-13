import re

from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):

    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control border-dark',
                'placeholder': 'Divya Agarwal'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control border-dark',
                'placeholder': 'divya@example.com'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control border-dark',
                'placeholder': 'Purpose'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control border-dark',
                'rows': 5,
                'placeholder': 'Brief explanation related to subject'
            }),
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not re.match(r'^[A-Za-z ]+$', name):
                raise forms.ValidationError("Name should contain only alphabets.")
        return name

    def clean_subject(self):
        subject = self.cleaned_data.get('subject')
        if not re.match(r'^[A-Za-z ]+$', subject):
            raise forms.ValidationError("Subject should contain only alphabets.")
        return subject