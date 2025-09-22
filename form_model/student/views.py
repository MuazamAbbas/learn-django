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
            confirm_password = form.cleaned_data['confirm_password']

            print('Name: ',name)
            print('Email: ',email)
            print('Password: ',password)
            print('Confirm_Password: ',confirm_password)
            # Syntax:- save(commit=False/True)
            # Saving Data into Database
            # pr = Profile(name=name, email=email, password=password)
            # pr.save()

            # Update Data into Database
            # pr = Profile(id=2, name=name, email=email, password=password)
            # pr.save()

            #Delete Data from Database
            # pr = Profile(id=2)
            # pr.delete()


            return HttpResponseRedirect('/student/register')
    else:
        form = Registration()
    return render(request, 'student/register.html', {'form':form})


# def register(request):
#     if request.method == 'POST':
#         obj = Profile.objects.get(id=3)
#         form = Registration(request.POST, instance=obj)
#         if form.is_valid():
          
#             form.save()

#             return HttpResponseRedirect('/student/register')
#     else:
#         form = Registration()
#     return render(request, 'student/register.html', {'form':form})