"""
URL configuration for SampleAPI project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.urls import path
from AppAPI import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('myclass/',views.MyClass.as_view()),
    path('new1/',views.MyClass2.as_view()),
    path('new2/',views.Greetings.as_view()),
    path('new3/',views.NumberView.as_view()),
    path('new4/',views.SubtractView.as_view()),
    path('new5/',views.Armstrong.as_view()),
    path('new6/',views.Harshad.as_view()),
    path('new7/',views.Factorial.as_view())
]
