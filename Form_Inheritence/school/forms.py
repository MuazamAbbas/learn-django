from django import forms
from django.forms import ModelForm
from .models import Profile

class StudentRegistration(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['student_name', 'email', 'password']
    
        widgets = {
            'password': forms.PasswordInput(attrs={'class': 'form-control'}),
        }

class TeacherRegistration(StudentRegistration):
    class Meta(StudentRegistration.Meta):
        fields = ['teacher_name', 'email', 'password']