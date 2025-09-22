from django import forms
from student.models import Profile


# class Registration(forms.Form):
#     name = forms.CharField(error_messages={'required':'Name is required'})
#     email = forms.EmailField(error_messages={'required':'Email is required'})
#     password = forms.CharField(error_messages={'required':'Password is required'}, widget=forms.PasswordInput)

class Registration(forms.ModelForm):
    name = forms.CharField(max_length=50)
    confirm_password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = Profile
        # fields = ['name', 'email', 'password']
        fields = '__all__'
        # exclude = ['password']
        labels = {
            'name':'Enter Name',
            'email':'Enter Email',
            'password':'Enter Password'
        }

        error_messages = {
            'name':{
                'required':'Name is required'
            },
            'email':{
                'required':'Email is required'
            },
            'password':{
                'required':'Password is required'
            }
        }
        widgets = {
            'password':forms.PasswordInput(attrs={'class': 'pwdclass'
            }),
            'name':forms.TextInput(attrs={'class': 'pwdclass', 'placeholder':'Yahan naam likhiye...'
            })
        }