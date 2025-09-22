from django import forms
from django.core.validators import MinLengthValidator

# Field Type Examples
GENDER_CHOICES = [
    ('M', 'Male'),
    ('F', 'Female'),
    ('O', 'Other')]

INTERESTS_CHOICES = [
    ('tech', 'Technology'),
    ('art', 'Art'),
    ('sports', 'Sports')]

# class DemoForm(forms.Form):
#     # Basic Fields
#     name = forms.CharField()
#     email = forms.EmailField()
#     pin_code = forms.IntegerField()

#     # Additional Field Types
#     age = forms.FloatField()
#     date_of_birth = forms.DateField()
#     appointment_time = forms.TimeField()
#     appointment_datetime = forms.DateTimeField()
#     is_subscribed = forms.BooleanField()
#     agree_terms = forms.NullBooleanField()

#     # Choice Fields
#     gender = forms.ChoiceField(choices=GENDER_CHOICES)
#     interests = forms.MultipleChoiceField(choices=INTERESTS_CHOICES)

#     # File and URL Fields
#     profile_image = forms.ImageField()
#     resume = forms.FileField()
#     website = forms.URLField()

#     # Other Specialized Fields
#     phone_number = forms.RegexField(regex=r'^\+?1?\d{9,15}$')
#     password = forms.CharField(widget=forms.PasswordInput())
#     slug = forms.SlugField()
#     ip_address = forms.GenericIPAddressField()
#     rating = forms.DecimalField()


# class DemoForm(forms.Form):
#     # Basic Fields
#     name = forms.CharField(
#     label="Full Name", #Sets label displayed next to the field

#     max_length=100, #Limits input length to 100 characters 
    
#     label_suffix=":", #Sets the suffix after the label (default is ':')

#     initial="Enter your full name", #Sets an initial placeholder value

#     help_text="Enter your  legal name here", #Provides guidance for the user
    
#     #Validates that input has at least 3 chararacters
#     validators=[MinLengthValidator(3)]
#     )

#     email = forms.EmailField(
#         label="Email Address", #Sets a user-friendly label for this email field

#         disabled=True, #Disables field input (useful for readonly fields)
#     )

#     pin_code = forms.IntegerField(
#         label="Pin Code", #Sets the field label
#         min_value=100000, #Ensures minimum values is 100000
#         max_value=999999, #Ensures maximum value is 999999
#         error_messages={
#             'min_value': 'Pin code must be at least 6 digits.',
#             'max_value': 'Pin code can be at most 6 digits.'
#         }
#     )

#     # Additional Field Types
#     age = forms.FloatField(
#         label="Age", #Sets the label for the age field
#         min_value=0 #Ensures a non-negative age
#     )

#     date_of_birth = forms.DateField(
#         label="Date of Birth", #Sets label for date field
#         required=False, #Field is optional
#         help_text="Enter your birth date in YYYY-MM-DD format" #Guidance text
#     )

#     appointment_time = forms.TimeField(
#         label="Appointment Time", #Sets label for time field
#         required=False, #Field is optional
#     )

#     appointment_datetime = forms.DateTimeField(
#         label="Appoinment Date & Time", #Sets label for datetime field
#         required=False, #Field is optional
#     )

#     is_subscribed = forms.BooleanField(
#         label="Subscribe to Newsletter", #Sets labels for boolean fields
#         required=False, #Field is optional
#     )

#     agree_terms = forms.NullBooleanField(
#         label="Do you agree with terms?", #Sets label for a three-state boolean field
#     )

#     #Choice Fields
#     gender = forms.ChoiceField(
#         label="Gender", #Sets label for gender field
#         choices=GENDER_CHOICES
#     )

#     interests = forms.MultipleChoiceField(
#         label="Interests", #Sets label for multiple-choice field
#         choices=INTERESTS_CHOICES,
#         required=False, #Field is optional
#     )

#     # Files and Fields
#     profile_image = forms.ImageField(
#         label="Profile Image", #Sets label for image upload
#         required=False, #Field is optional
#     )

#     resume = forms.FileField(
#         label="Upload Resume", #Sets label for file upload
#         required=False, #Field is optional
#     )

#     website = forms.URLField(
#         label="Personal Website", #Sets label for URL field
#         required=False, #Field is optional
#     )

#     #Other Specialized Fields
#     phone_number = forms.RegexField(
#         label="Phone Number", #Sets label for phone number field
#         regex=r'^\+?1?\d{9,15}$', #Regex pattern ensures valid phone format
#         error_messages={
#             'invalid': 'Enter a valid phone number, e.g., +123456789.'
#         }
#     )

#     password = forms.CharField(
#         label="Password", #Sets label for password field
#         max_length=50, #Limits input to 50 characters
#         widget=forms.PasswordInput(), #Masks input for password security
#         validators=[MinLengthValidator(8)], #Minimum length validation for password
#         error_messages={
#             'min_length': 'Password must be at least 8 characters long.'
#         }, #Custom error
#     )

#     slug = forms.SlugField(
#         label="Slug", #Sets label for slug field
#         max_length=50, #Limits slug input to 50 characters
#     )

#     ip_address = forms.GenericIPAddressField(
#         label="IP Address", #Sets label for IP address field
#         protocol='both', #Allow both IPv4 and IPv6 address
#         unpack_ipv4=False, #Maintains IPv4 address in standard form
#         localize=True, #Format the IP address according to local
#     )

#     rating = forms.DecimalField(
#         label="Rating", #Sets label for decimal field
#         max_digits=3, #Allow up to 3 total digits, e.g., 9.5
#         decimal_places=1, #Specifies 1 decimal place for rating
#         min_value=0, #Sets minimum allowed value
#         max_value=10, #Sets maximum allowed value
#         initial=5.0, #Sets an initial rating value
#         help_text="Provide a rating between 0 and 10",
#         localize=True, #Localizes the number format based on user local
#     )

class DemoForm(forms.Form):
    # Text Input Widgets
    name = forms.CharField(
        label="CharField with TextInput", #Standard text input field
        widget=forms.TextInput(attrs={'placeholder': 'Type here...', 'class':'myclass'}), #Basic text input widget
    )

    password = forms.CharField(
        label="Password Field", #Password input (masks input for security)
        widget=forms.PasswordInput(
            attrs={'placehold': 'Enter password'}, #Password widget
        )
    )

    key = forms.CharField(
        label="Hidden Field", #Hidden input field (invisible to user)
        widget=forms.HiddenInput(), #Hidden input widget for storing non-visible data
    )

    email = forms.EmailField(
        label="Email Field", #Email-specific input field
        widget=forms.EmailInput(
            attrs={'placeholder': 'name@example.com'}
        ), #Email widget
    )

    URL = forms.URLField(
        label="URL Field", #URL-specific input field
        widget=forms.URLInput(
            attrs={'placeholder': 'https://example.com'}
        ), #URL widget
    )

    pin_code = forms.IntegerField(
        label="Number Field", #Number input field for integers
        widget=forms.NumberInput(
            attrs={'min':'0', 'max':'100'}
        ), #Number input with min/max attributes
    )

    DOB = forms.DateField(
        label="Date Field", #Date input for dates only
        widget=forms.DateInput(
            attrs={'type':'date', 'placeholder':'YYYY-MM-DD'}
        ), #Date widget with placeholder
    )

    Meeting_Time = forms.TimeField(
        label="Time Field", #Time input field
        widget=forms.TimeInput(
            attrs={'type':'time','placeholder': 'HH:MM:SS'}
        ), #Time widget with placeholder
    )

    datetime_field = forms.DateTimeField(
        label="DateTime Field", #DateTime input field for both date and time
        widget=forms.DateTimeInput(
            attrs={'type':'datetime-local','placeholder': 'YYYY-MM-DD HH:MM:SS'}
        ), #DateTime widget
    )

    # Textarea Widget
    Post_Content = forms.CharField(
        widget=forms.Textarea(
            attrs={'placeholder':'Enter multiple lines of text...'}
        ), #Textarea Widget
    )

    # Checkbox Widget
    boolean_field = forms.BooleanField(
        label="Boolean Field", #Checkbox for true/false input
        widget=forms.CheckboxInput(), #Checkbox widget
    )

    null_boolean_field = forms.NullBooleanField(
        label="Null Boolean Field", #Allows for three states: True, False, or Unknown
        widget=forms.NullBooleanSelect(), #Dropdown with Yes, No, Unknown options
    )

    # Select Widgets
    choice_field = forms.ChoiceField(
        label="Choice Field", #Single choice from dropdown
        choices=GENDER_CHOICES,
        widget=forms.Select(), #Standard dropdown selection widget
    )

    multiple_choice_field = forms.MultipleChoiceField(
        label="Multiple Choice Field", #Allows selection of multiple options
        choices=INTERESTS_CHOICES,
        widget=forms.SelectMultiple(), #Multi-select dropdown widget
    )

    radio_choice_field = forms.ChoiceField(
        label="Radio Choice Field", #Single choice with radio buttons
        choices=[('1', 'Option A'), ('2', 'Option B')],
        widget=forms.RadioSelect(), #Radio button widget
    )

    # File Upload Widgets
    file_field = forms.FileField(
        label="File Field", #File upload input
        widget=forms.FileInput(), #Basic file upload widget
    )

    image_file = forms.ImageField(
        label="Image Field", #Image file upload input
        widget=forms.ClearableFileInput(), #File upload with option to clear existing file
    )

    slug_field = forms.SlugField(
        label="Slug Field", #Slug (URL-friendly) input field
        widget=forms.TextInput(
            attrs={'placeholder':'my-slug'}
        ), #Text input with slug form suggestion
    )

    ip_address_field = forms.GenericIPAddressField(
        label="IP Address Field", #Input for IPv4 or IPv6 addresses
        widget=forms.TextInput(
            attrs={'placeholder':'127.0.0.1'}
        ), #Text input with IP format suggestion
    )

    time_duration_field = forms.DurationField(
        label="Duration Field", #Input for time duration
        widget=forms.TextInput(
            attrs={'placeholder':'hh:mm:ss'}
        ), #Text input with duration placeholder
    )

    decimal_field = forms.DecimalField(
        label="Decimal Field", #Decimal number input
        max_digits=5, #Maximum number of total digits
        decimal_places=2, #Number of digits after the decimal
        widget=forms.NumberInput(
            attrs={'step': '0.1'}
        ), #Number input with step size for increments
    )

    # MultiWidgets
    split_date_time = forms.SplitDateTimeField(
        label="Split Date and Time Field", #Date and time input split into separate fields
        widget=forms.SplitDateTimeWidget(), #Widget that provides two fields for date and time
    )

    split_hidden_date_time = forms.SplitDateTimeField(
        label="Hidden DateTime Field", #Hidden version of SplitDateTimeField
        widget=forms.SplitHiddenDateTimeWidget(), #Hidden widget for split datetime
    )