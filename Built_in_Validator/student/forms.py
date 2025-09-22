from django import forms
from django.core import validators

# Custom validators
def start_with_s(value):
    if value[0].lower() != 's':
        raise forms.ValidationError("Beta 'S' waali hi email chale. ")

#Built-in Validators
class Registration(forms.Form):
    name = forms.CharField(
        validators=[
            validators.MaxLengthValidator(10),
            validators.MinLengthValidator(3)
        ])
    email = forms.EmailField(validators=[start_with_s])
    password = forms.CharField(widget=forms.PasswordInput)


