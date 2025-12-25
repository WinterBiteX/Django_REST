from django.urls import path
from MyApp import views

urlpatterns = [
    path("register/",views.Registration.as_view()),
    path('login/',views.LoginView.as_view()),
    path('user/',views.UserView.as_view()),
    path('logout/',views.LogoutView.as_view())

]
