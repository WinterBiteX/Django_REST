from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
import datetime


class MyClass(APIView):
    def get(self,request):
        return Response({"message":"Introduction to API's"})

class MyClass2(APIView):
    def get(self,request):
        return Response({"message":"Welcome to API INtroductions"})

class Greetings(APIView):
    def get(self,request):
        current_time = datetime.datetime.now()
        current_hour = current_time.hour
        if current_hour < 12:
            msg = "Good Morning..!"
        elif current_hour < 15:
            msg = "Good Evening..!"
        elif current_hour < 18:
            msg = "Good Afternoon...!"
        else:
            msg = "Good Night...!"
        return Response({msg})
class NumberView(APIView):
    def post(self,request):
        num1 = request.data.get("num1")
        num2= request.data.get("num2")
        sum = num1+num2
        print(sum)
        return Response({"Result":sum})
class SubtractView(APIView):
    def post(self,request):
        num1 = request.data.get("num1")
        num2 = request.data.get("num2")
        diff = num2 -num1
        return Response({"Diffrence":diff})
class Armstrong(APIView):
    def post(self,request):
        number = request.data.get("number")
        length = len(str(number))
        temp = number
        sum = 0
        while(number > 0):
            digit = number % 10
            sum = sum + digit**length
            number = number//10
        if (temp==sum):
            msg = "The {} number is Armstrong Number".format(temp)
        else:
            msg = "The {} number is not an Armstrong Number".format(temp)

        return Response({"Message":msg})

class Harshad(APIView):
    def post(self,request):
        number = request.data.get("number")
        temp = number
        sum = 0
        while(number > 0):
            digit = number%10
            sum = sum + digit
            number = number//10

        if temp%sum == 0:
            msg = "The number {} is an harshad number!".format(temp)
        else:
            msg = "The number {} is not an harshad number!".format(temp)
        return Response({"Message":msg})

class Factorial(APIView):
    def post(self,request):
        number = request.data.get("number")
        fact = 1
        for i in range(1,number+1):
            fact = fact * i

        return Response({"Result":fact})

# Create your views here.
