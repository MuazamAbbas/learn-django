from django.shortcuts import render
from datetime import datetime

# Create your views here.

# Example 1 - Variables
# def learn_django(req):
#     return render(req, 'course/django.html', context={'cname':'Django 5'})

# def learn_django(req):
#     name = 'Django'
#     duration = '4 Months'
#     seats = 10
#     course_details = {'na': name, 'du':duration, 'st':seats}
#     return render(req, 'course/django.html', context=course_details)

# Examples 2 - Filter
# def learn_django(req):
#     return render(req, 'course/django.html', context={'name':'Django', 'desc':'Django is awesome web framework'})

# Examples 3 - Date and Time
# def learn_django(req):
#     d = datetime.now()
#     return render(req, 'course/django.html', context={'dt': d})

# Examples 4 - Float Format
# def learn_django(req):
#     return render(req, 'course/django.html', context={'p1':56.24321, 'p2':56.000, 'p3':56.37000 })

# Examples 5 - If Tag
# def learn_django(req):
#     return render(req, 'course/django.html', context={'nm': '')

# def learn_django(req):
#     return render(req, 'course/django.html', context={'nm': 'Amina'})

# def learn_django(req):
#     return render(req, 'course/django.html', context={'nm': 'Amina', 'st':10})

# def learn_django(req):
#     return render(req, 'course/django.html', context={'nm': 'Amina', 'st':10})

# Examples 6 - For Loop Tag
# def learn_django(req):
#     students = {'names': ['Abru', 'Sonia', 'Amina', 'Muazam']}
#     return render(req, 'course/django.html', context=students)

# Examples 7
# def learn_django(req):
#     stu = {
#         'stu1':{'name':'Abru', 'roll':101},
#         'stu2':{'name':'Sonia', 'roll':102},
#         'stu3':{'name':'Amina', 'roll':103},
#         'stu4':{'name':'Muazam', 'roll':103},
#     }
#     students = {'student': stu}
#     return render(req, 'course/django.html', context=students)


# Examples 8
# def learn_django(req):
#     student = {'name': 'Abru', 'roll': 101}

#     return render(req, 'course/django.html', context={'student': student})

# Examples 9
# def learn_django(req):
#     student = {
#         'stu1':{'name':'Abru', 'roll':101},
#         'stu2':{'name':'Sonia', 'roll':102},
#         'stu3':{'name':'Amina', 'roll':103},
#         'stu4':{'name':'Muazam', 'roll':103},
#     }

#     return render(req, 'course/django.html', context={'student': student})


# Static Files Concepts
def learn_django(req):
    student = {'name': 'Abru', 'roll': 101}

    return render(req, 'course/django.html', context={'nm': 'Djano 5.x'})






def learn_fastApi(req):
    seats = 10
    coursedetails = {'cname': 'Fast API', 'version': '3.0', 'st': seats}

    return render(req, 'course/fastapi.html', coursedetails)
