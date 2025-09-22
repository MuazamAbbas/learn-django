from django import forms
from student.models import Profile

GENDER_CHOICES = (
    ('M', 'Male'),
    ('F', 'Female'),
    ('O', 'Other'),
)

JOB_CITY_CHOICE = [
    ('Karachi', 'Karachi'),
    ('Lahore', 'Lahore'),
    ('Islamabad', 'Islamabad'),
    ('Rawalpindi', 'Rawalpindi'),
    ('Faisalabad', 'Faisalabad'),
    ('Multan', 'Multan'),
    ('Peshawar', 'Peshawar'),
    ('Quetta', 'Quetta'),
    ('Hyderabad', 'Hyderabad'),
    ('Sialkot', 'Sialkot'),
    ('Gujranwala', 'Gujranwala'),
    ('Gujrat', 'Gujrat'),
    ('Bahawalpur', 'Bahawalpur'),
    ('Sukkur', 'Sukkur'),
    ('Mirpur', 'Mirpur'),
    ('Muzaffarabad', 'Muzaffarabad'),
]

class ProfileForm(forms.ModelForm):
    gender = forms.ChoiceField(
        choices=GENDER_CHOICES,
        widget=forms.RadioSelect,
        )
    
    job_city = forms.MultipleChoiceField(
        choices=JOB_CITY_CHOICE,
        widget=forms.CheckboxSelectMultiple,
        label='Preferred Job Cities',
        help_text='Select one or more cities where you prefer to work.',
        )

    class Meta:
        model = Profile
        fields = [
            'name', 'dob', 'gender', 'locality', 'city', 'pin', 'state', 'mobile', 'email', 'job_city',
            'profile_image', 'my_file'
        ]

        labels = {
            'name': 'Full Name',
            'dob': 'Date of Birth',
            'locality': 'Address',
            'city': 'City',
            'pin': 'Pin Code',
            'state': 'State',
            'mobile': 'Mobile Number',
            'email': 'Email ID',
            'job_city': 'Job City',
            'profile_image': 'Profile Image',
            'my_file': 'Resume',
        }

        help_texts = {
            'profile_image': 'Optinal: Upload a profile image',
            'my_file': 'Optinal: Attach any additional document (PDF, DOCX, etc)',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'dob': forms.DateInput(attrs={'class': 'form-control', 'id':'datepicker', 'type':'date'}),
            'gender': forms.TextInput(attrs={'class': 'form-control'}),
            'locality': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Write your area name'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Write your city Name'}),
            'pin': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '6-digit PIN code'}),
            'state': forms.Select(attrs={'class': 'form-control'}),
            'mobile': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '10-digit mobile number'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Address'}),
        }