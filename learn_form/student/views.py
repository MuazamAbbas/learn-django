from django.shortcuts import render
from student.forms import Registration, Login

# Create your views here.
def registation(req):
    # form = Registration()
    form = Registration(field_order=['email', 'city'])
    return render(req, 'student/registration.html', context={'form':form})

def login(req):
    # login = Login(auto_id='amina_%s')
    # login = Login(auto_id=True)
    # login = Login(auto_id=False)
    # login = Login(auto_id='sonam')
    # login = Login(label_suffix='A')
    # login = Login(label_suffix=' ')
    # login = Login(initial={'email':'amina@gmail.com', 'password':'12345'})
    # login = Login(auto_id='amina_%s',label_suffix='A', initial={'email':'amina@gmail.com', 'password':'12345'})

    login = Login()
    return render(req, 'student/login.html', context={'login':login})