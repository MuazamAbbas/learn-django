from django.shortcuts import render

# Create your views here.
def home(request):
   context = {'data':'Hello I am django developer. I am also creating educational vudeos. I am not human.'}
   return render(request, 'student/home.html', context)