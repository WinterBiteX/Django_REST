from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response


class my_class(APIView):
    def get(self,request):
        return Response({"message":"Welcome to api restframework!"})

class Arm_Strong_Numbers(APIView):
    def post(self,request):
        number = request.data.get("number")
        con_number = int(number)
        temp = con_number
        length = len(str(con_number))
        sum  = 0
        while con_number > 0:
            digit = con_number%10
            sum = sum + digit**length
            con_number = con_number//10
        if (temp == sum):
            return Response({"Message":"The Entered Number is ArmStrong Number!"})
        else:
            return Response({"Message":"The Entered Number is not an ArmStrong Number!"})


# Create your views here.
