from django.shortcuts import render
from EmpApp.models import Employee_Db,Job_Db
from django.http.response import JsonResponse
from EmpApp.serializers import EmployeeSerializer,JobSerializer
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
@csrf_exempt
def EmployeeAPI(request,id=0):
    if request.method == "GET":
        x = Employee_Db.objects.all()
        obj = EmployeeSerializer(x,many=True)
        return JsonResponse(obj.data,safe=False)
    elif request.method == "POST":
            x = JSONParser().parse(request)
            obj = EmployeeSerializer(data = x)
            if obj.is_valid():
                obj.save()
                return JsonResponse("Data saved successfully!",safe=False)
            return JsonResponse("Invalid Data!",safe=False)
    elif request.method == "PUT":
        x = JSONParser().parse(request)
        y = Employee_Db.objects.get(Emp_Id = x['Emp_Id'])
        obj = EmployeeSerializer(y ,data = x)
        if obj.is_valid():
            obj.save()
            return JsonResponse("Data updated successfully!",safe=False)
        return JsonResponse("Invalid Data.",safe = False)
    elif request.method == "DELETE":
        x = Employee_Db.objects.get(Emp_Id=id)
        x.delete()
        return JsonResponse("Data deleted successfully.",safe=False)
@csrf_exempt
def JobAPI(request,id=0):
    if request.method == "GET":
        x = Job_Db.objects.all()
        obj = JobSerializer(x,many=True)
        return JsonResponse(obj.data,safe=False)
    elif request.method == "POST":
        x = JSONParser().parse(request)
        obj = JobSerializer(data = x)
        if obj.is_valid():
            obj.save()
            return JsonResponse("Data saved successfully.",safe=False)
        return JsonResponse("Invalid Data.",safe=False)
    elif request.method == "PUT":
        x = JSONParser().parse(request)
        y = Job_Db.objects.get(Job_Id = x['Job_Id'])
        obj = JobSerializer(y,data = x)
        if obj.is_valid():
            obj.save()
            return JsonResponse("Data updated successfully.",safe=False)
        return JsonResponse("Invalid Data.",safe=False)
    elif request.method == "DELETE":
        obj = Job_Db.objects.get(Job_Id = id)
        obj.delete()
        return JsonResponse("Data removed successfully",safe=False)





# Create your views here. nbb
