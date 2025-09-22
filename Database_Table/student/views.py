from django.shortcuts import render
from student.forms import Registration
from django.http import HttpResponseRedirect
from student.models import Profile

# Create your views here.
def register(request):
    if request.method == 'POST':
        form = Registration(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            # Save Data into Database
            user = Profile(name = name, email = email, password = password)
            user.save()

            # Update Data into Database
            # user = Profile(id = 1, name = name, email = email, password = password)
            # user.save()

            # Delete Data from Database
            # user = Profile(id = 1)
            # user.delete()

            return HttpResponseRedirect('/student/register')
    else:
        form = Registration()
    return render(request, 'student/register.html', {'form':form})