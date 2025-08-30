from django import forms
from .models import *

class itemform(forms.ModelForm):
    class Meta:
        model =item
        fields = '__all__' 