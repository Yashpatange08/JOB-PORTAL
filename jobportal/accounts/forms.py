from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class CustomCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = UserCreationForm.Meta.fields + ('role',)
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Apply standard classes to fields for styling
        for field_name, field in self.fields.items():
            if field_name == 'role':
                field.widget.attrs.update({'class': 'role-select'})
