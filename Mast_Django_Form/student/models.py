from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator


def validate_pin_length(value):
    if len(str(value)) != 6:
        raise ValidationError('The PIN code must be exactly 6 digits.')


STATE_CHOICE = (
    ('Azad Jammu and Kashmir', 'AJK'),
    ('Balochistan', 'BA'),
    ('Gilgit-Baltistan', 'GB'),
    ('Islamabad Capital Territory', 'ICT'),
    ('Khyber Pakhtunkhwa', 'KP'),
    ('Punjab', 'PB'),
    ('Sindh', 'SD'),
)

# (
#     ('Andaman and Nicobar Islands', 'A&N Islands'),
#     ('Andhra Pradesh', 'AP'),
#     ('Arunachal Pradesh', 'AR'),
#     ('Assam', 'AS'),
#     ('Bihar', 'BR'),
#     ('Chandigarh', 'CH'),
#     ('Chhattisgarh', 'CT'),
#     ('Dadra and Nagar Haveli', 'DN'),
#     ('Daman and Diu', 'DD'),
#     ('Delhi', 'DL'),
#     ('Goa', 'GA'),
#     ('Gujarat', 'GJ'),
#     ('Haryana', 'HR'),
#     ('Himachal Pradesh', 'HP'),
#     ('Jammu and Kashmir', 'JK'),
#     ('Jharkhand', 'JH'),
#     ('Karnataka', 'KA'),
#     ('Kerala', 'KL'),
#     ('Lakshadweep', 'LD'),
#     ('Madhya Pradesh', 'MP'),
#     ('Maharashtra', 'MH'),
#     ('Manipur', 'MN'),
#     ('Meghalaya', 'ML'),
#     ('Mizoram', 'MZ'),
#     ('Nagaland', 'NL'),
#     ('Odisha', 'OR'),
#     ('Puducherry', 'PY'),
#     ('Punjab', 'PB'),
#     ('Rajasthan', 'RJ'),
#     ('Sikkim', 'SK'),
#     ('Tamil Nadu', 'TN'),
#     ('Telangana', 'TG'),
#     ('Tripura', 'TR'),
#     ('Uttar Pradesh', 'UP'),
#     ('Uttarakhand', 'UK'),
#     ('West Bengal', 'WB')
# )


# Create your models here.
class Profile(models.Model):
    name = models.CharField(max_length=100)
    dob = models.DateField(auto_now=False, auto_now_add=False)
    gender = models.CharField(max_length=1)
    locality = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    pin = models.PositiveBigIntegerField(
        validators=[validate_pin_length], help_text='Enter 6-digit pin code')
    state = models.CharField(choices=STATE_CHOICE, max_length=100)
    mobile = models.CharField(
        max_length=10,
        validators=[RegexValidator(regex=r'^\d{10}$')],
        help_text='Enter 10-digit mobile number'
    )
    email = models.EmailField()
    job_city = models.CharField(max_length=50)
    profile_image = models.ImageField(upload_to='profileimg', blank=True)
    my_file = models.FileField(upload_to='doc', blank=True)

