"""
URL configuration for demo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from app import views as ap

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', ap.home, name='Home'),
    path('dj/', ap.learn_django, name='learn_django', kwargs={'Status': 'OK'}),
    path('py/', ap.learn_python, name='learn_python'),
    path('math/', ap.learn_math, name='learn_math'),
    path('php/', ap.learn_php, name='learn_php'),
    path('course/', include('course.urls'))
]
