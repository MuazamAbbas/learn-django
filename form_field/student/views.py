from django.shortcuts import render
from student.form import Registration, Address, Login

# Create your views here.
def registration(req):
    fm = Registration(auto_id=True, initial={'email':''})
    return render(req, 'student/registration.html', {'form':fm})

def address(req):
    fm = Address()
    return render(req, 'student/address.html', {'form':fm})

def login(req):
    fm = Login()
    return render(req, 'student/login.html', {'form':fm})