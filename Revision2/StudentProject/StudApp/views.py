from django.shortcuts import render
from StudApp.models import StudentDb
from StudApp.serializers import StudentSerializers
from django.http.response import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser
from django.core.files.storage import default_storage



@csrf_exempt
def StudentAPI(request,id = 0):
    if request.method == "GET":
        x = StudentDb.objects.all()
        obj = StudentSerializers(x,many = True)
        return JsonResponse(obj.data,safe= False)

    elif request.method == "POST":
        x = JSONParser().parse(request)
        obj = StudentSerializers(data = x)
        if obj.is_valid():
            obj.save()
            return JsonResponse("Data Successfully Saved..!",safe=False)
        return JsonResponse("Invalid Input!",safe=False)

    elif request.method == "PUT":
        x = JSONParser().parse(request)
        y = StudentDb.objects.get(Stud_Id = x['Stud_Id'])
        obj = StudentSerializers(y,data = x)
        if obj.is_valid():
            return JsonResponse("Data Successfully Updated...!",safe=False)
        return JsonResponse("Invalid",safe=False)

    elif request.method == "DELETE":
        x = StudentDb.objects.get(Stud_Id = id)
        x.delete()
        return JsonResponse("Data Successfully Removed....!")
@csrf_exempt
def save_image(request):
    img = request.FILES['profile']
    obj = default_storage.save(img.name,img)
    return JsonResponse(obj,safe=False)



# Create your views here.
