from django import forms

# Clean and Validate Field Specific
# class Registration(forms.Form):
#     name = forms.CharField()
#     email = forms.EmailField()
#     password = forms.CharField(widget=forms.PasswordInput)

#     def clean_name(self):
#         # name_value = self.cleaned_data.get('name')
#         name_value = self.cleaned_data['name']
#         if len(name_value) < 4:
#             raise forms.ValidationError("Beta 4 character se ziada enter karo.")
#         return name_value
    
#     def clean_email(self):
#         email_value = self.cleaned_data['email']
#         domain = email_value.split('@')[-1]
#         print(domain)
#         if domain != 'gmail.com':
#             raise forms.ValidationError("Chal beta gmail enter kar.")
#         return email_value


# Clean and Validate DJango Form All at Once
class Registration(forms.Form):
    name = forms.CharField()
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        name_value = cleaned_data.get('name')
        email_value = cleaned_data.get('email')
        domain = email_value.split('@')[-1]

        if name_value and len(name_value) < 4:
            self.add_error('name', 'Beta 4 character se ziada enter karo.')
        
        if email_value and len(email_value) < 15:
            self.add_error('email', 'Beta 20 character se ziada enter karo.')
        elif email_value and domain != 'gmail.com':
            self.add_error('email', "Chal beta gmail enter kar.")

        return cleaned_data