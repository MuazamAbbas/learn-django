from django.urls import path
from course import views

urlpatterns = [
    path('django/', views.learn_django, name='learn_django'),
    path('fastapi/', views.learn_fastApi, name='learn_fastapi'),
]