from django import forms

# class Registration(forms.Form):
#     name = forms.CharField(error_messages={'required':'Bhai sab ye zaruri hai.'})
#     email = forms.EmailField(error_messages={'required':'Bhai sab ye zaruri hai.'}, min_length=5, max_length=50)
#     password = forms.CharField(error_messages={'required':'Bhai sab ye zaruri hai.'}, widget=forms.PasswordInput, min_length=5, max_length=50)


class Registration(forms.Form):
    error_css_class = 'myerror'
    required_css_class = 'required'
    name = forms.CharField(error_messages={'required':'Bhai sab ye zaruri hai.'})
    email = forms.EmailField(error_messages={'required':'Bhai sab ye zaruri hai.'}, min_length=5, max_length=50)
    password = forms.CharField(error_messages={'required':'Bhai sab ye zaruri hai.'}, widget=forms.PasswordInput, min_length=5, max_length=50)


