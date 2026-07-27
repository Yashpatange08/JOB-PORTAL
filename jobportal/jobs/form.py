from django import forms
from .models import job

class jobform(forms.ModelForm):
    class Meta:
        model = job
        fields = ['title', 'Compony_Name', 'description', 'location', 'salary']

         