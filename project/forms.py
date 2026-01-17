from django import forms
from .models import *

class projectForms(forms.ModelForm):
    class Meta:
        model = ProjectModel
        fields = '__all__'
        excludes = ["created_by"]
