from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse('Home Page')

def learn_django(request, **kawrgs):
    status = kawrgs.get('Status', 'Not Allowed')
    return HttpResponse(f'<h1>Hello from Django {status}<h1>')

def learn_python(request):
    return HttpResponse('<h1>Hello from Python<h1>')

def learn_math(request):
    a = 10 + 10
    return HttpResponse(a)

def learn_php(request):
    lang = '<h1>Hello from PHP<h1>'
    return HttpResponse(lang)