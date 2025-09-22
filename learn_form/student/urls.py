from django.urls import path
from student.views import registation, login

urlpatterns = [
    path('register/', registation, name='registation'),
    path('login/', login, name='login'),
]
