"""
URL configuration for Myproject project.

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
from MyApp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('myclass/',views.Myclass.as_view(),name="myclass"),
    path('mysecondclass/',views.My_Second_Class.as_view(),name="mysecondclass"),
    path('greetings/',views.greetings.as_view(),name="greetings"),
    path('post_method/',views.post_method.as_view(),name="post_method"),
    path('post_method2/',views.post_method2.as_view(),name="post_method2"),
    path('post_method3/',views.post_method3.as_view(),name="post_method3"),
    path('post_method4/',views.post_method4.as_view(),name="post_method4"),
    path('factorial/',views.Factorial.as_view(),name="factorial"),
]
