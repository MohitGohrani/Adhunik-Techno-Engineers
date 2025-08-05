from django import forms
from .models import Submit_form

class ServiceRequestForm(forms.ModelForm):
    SERVICE_CHOICES = [
        ('', 'Select a Service'),  # <-- This is the placeholder!
        ('Plumbing Systems', 'Plumbing Systems'),
        ('Fire Fighting Solutions', 'Fire Fighting Solutions'),
        ('Fire Alarm Systems', 'Fire Alarm Systems'),
        ('HVAC Solutions', 'HVAC Solutions'),
        ('Electrical Installations', 'Electrical Installations'),
        ('Civil Turnkey Projects', 'Civil Turnkey Projects'),
    ]

    service = forms.ChoiceField(choices=SERVICE_CHOICES, widget=forms.Select(attrs={
        'class': 'form-select bg-light border-0',
        'style': 'height: 55px;',
        'required': True,
    }))

    class Meta:
        model = Submit_form
        fields = ['name', 'email', 'service', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control bg-light border-0',
                'placeholder': 'Your Name',
                'style': 'height: 55px;',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control bg-light border-0',
                'placeholder': 'Your Email',
                'style': 'height: 55px;',
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control bg-light border-0',
                'placeholder': 'Message',
                'rows': 3,
            }),
        }

    