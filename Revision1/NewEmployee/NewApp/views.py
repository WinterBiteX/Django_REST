from django.shortcuts import render
from NewApp.models import EmployeeDb,JobDb
from NewApp.serializers import EmployeeSerializers,JobSerializers
from django.http.response import JsonResponse
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def EmployeeAPI(request,id = 0):
    if request.method == 'GET':
        x = EmployeeDb.objects.all()
        obj = EmployeeSerializers(x,many=True)
        return JsonResponse(obj.data,safe=False)

    elif request.method == 'POST':
        x = JSONParser().parse(request)
        obj = EmployeeSerializers(data = x)
        if obj.is_valid():
            obj.save()
            return JsonResponse("Data SuccessFully Saved...!",safe = False)
        return JsonResponse("Invalid Input",safe= False)

    elif request.method == 'PUT':
        x = JSONParser().parse(request)
        y = EmployeeDb.objects.get(Emp_Id = x['Emp_Id'])
        obj = EmployeeSerializers(y,data = x)
        if obj.is_valid():
            obj.save()
            return JsonResponse("Data Successfully Updated...!",safe=False)
        return JsonResponse("Invalid Input.",safe = False)

    elif request.method == 'DELETE':
        x = EmployeeDb.objects.get(Emp_Id = id)
        x.delete()
        return JsonResponse("Data Successfully Deleted...!",safe=False)

@csrf_exempt
def JobAPI(request,id = 0):
    if request.method == 'GET':
        x = JobDb.objects.all()
        obj = JobSerializers(x,many=True)
        return JsonResponse(obj.data,safe = False)

    elif request.method == "POST":
        x = JSONParser().parse(request)
        obj = JobSerializers(data = x)
        if obj.is_valid():
            obj.save()
            return JsonResponse("Data Successfully Saved..!",safe = False)
        return JsonResponse("Invalid.",safe = False)

    elif request.method == "PATCH":
        x = JSONParser().parse(request)
        y = JobDb.objects.get(Job_Id = x['Job_Id'])
        obj = JobSerializers(y,data = x)
        if obj.is_valid():
            obj.save()
            return JsonResponse("Data Saved Successfully..!",safe = False)
        return JsonResponse("Invalid.",safe = False)

    elif request.method == 'DELETE':
        x = JobDb.objects.get(Job_Id = id)
        x.delete()
        return JsonResponse("Data Removed!",safe=False)

# Create your views here.
