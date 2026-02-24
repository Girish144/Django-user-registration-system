from django import forms
from .models import register_model

class register_form(forms.Form):
    first_name=forms.CharField(max_length=60)
    last_name=forms.CharField(max_length=60)
    username=forms.CharField(max_length=60)
    email=forms.EmailField()
