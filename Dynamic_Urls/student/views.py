from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'student/home.html')

def profile(request, id):
    student = {'id':id}
    return render(request, 'student/profile.html', student)

# def profile(request, my_class, id):
#     student = {'my_class':my_class, 'id':id}
#     return render(request, 'student/profile.html', student)

# def profile(request, year):
#     student = {'year':year}
#     return render(request, 'student/profile.html', student)