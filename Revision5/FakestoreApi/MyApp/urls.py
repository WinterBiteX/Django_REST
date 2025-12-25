from django.urls import path
from MyApp import views


urlpatterns = [
    path("index/",views.home,name='index')
]
