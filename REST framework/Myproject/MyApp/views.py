import datetime

from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response


class Myclass(APIView):
    def get(self,request):
        return Response({"message":"Introduction to REST Framework"})
class My_Second_Class(APIView):
    def get(self,request):
        return Response({"message":"Welcome to REST Api's!"})
class greetings(APIView):
    def get(self,request):
        greet = ""
        current_time = datetime.datetime.now()
        current_hour = current_time.hour

        if current_hour < 12:
            greet = "Good Morning...!"
        elif current_hour < 13:
            greet = "Good Afternoon...!"
        elif current_hour < 18:
            greet = "Good Evening...!"
        else:
            greet = "Good Night...!"

        return Response({"Hello": greet})
class post_method(APIView):
    def post(self,request):
        val1 = request.data.get("Num1")
        val2 = request.data.get("Num2")
        sum = val1+val2
        return Response({"Result": sum})

class post_method2(APIView):
    def post(self,request):
        val1 = request.data.get("Num1")
        val2 = request.data.get("Num2")
        diff = val1-val2
        return Response({"Result": diff})
class post_method3(APIView):
    def post(self,request):
        val1 = request.data.get("Num1")
        val2 = request.data.get("Num2")
        mul = val1*val2
        return Response({"Result": mul})
class post_method4(APIView):
    def post(self,request):
        val1 = request.data.get("Num1")
        val2 = request.data.get("Num2")
        div = val1/val2
        return Response({"Result": div})

class Factorial(APIView):
    def post(self,request):
        fact = 1

        num = request.data.get("Num")
        for i in range(1,num+1):
            fact = fact * i
        return Response({"Factorial":fact})



# Create your views here.
