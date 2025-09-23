from django.shortcuts import render
from django.contrib import messages
from student.forms import StudentRegistration

# Create your views here.
def home(request):
    # messages.add_message(request, messages.SUCCESS, 'Your account has been created successfully.')
    # messages.add_message(request, messages.WARNING, 'This is a warning message.')
    # messages.add_message(request, messages.INFO, 'This is an info message.')
    # messages.add_message(request, messages.ERROR, 'Something went wrong.')

    messages.success(request, 'Your account has been created successfully.')
    messages.warning(request, 'This is a warning message.')
    messages.info(request, 'This is an info message.')
    messages.error(request, 'Something went wrong.')
    messages.debug(request, 'This is a debug message.')
    print(messages.get_level(request)) #20
    messages.set_level(request, messages.DEBUG)
    messages.debug(request, 'This is a debug after Set Level message.')
    print(messages.get_level(request)) #10

    return render(request,'student/home.html')

def registration(request):
    if request.method == 'POST':
        fm = StudentRegistration(request.POST)
        if fm.is_valid():
            fm.save()
            messages.success(request, 'Your account has been created successfully.')
    else:
        fm = StudentRegistration()
    return render(request,'student/registration.html', {'form':fm})