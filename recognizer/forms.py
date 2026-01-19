

from django import forms
from .models import PersonLog

class PersonLogForm(forms.ModelForm):
    class Meta:
        model = PersonLog
        fields = ['name', 'mobile', 'allowed_minutes']

