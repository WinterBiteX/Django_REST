from django.shortcuts import render
from StudApp.models import Student_Db
from StudApp.serializers import StudentSerializers
from django.http.response import JsonResponse
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
from django.core.files.storage import default_storage

@csrf_exempt
def StudentAPI(request,id = 0):
    if request.method == "GET":
        x = Student_Db.objects.all()
        obj = StudentSerializers(x,many=True)
        return JsonResponse(obj.data,safe=False)
    elif request.method == "POST":
        x = JSONParser().parse(request)
        obj = StudentSerializers(data = x)
        if obj.is_valid():
            obj.save()
            return JsonResponse("Data succcessfully saved!",safe=False)
        else:
            return JsonResponse("Invalid Data.",safe=False)
    elif request.method == "PUT":
        x = JSONParser().parse(request)
        y = Student_Db.objects.get(Stud_Id = x['Stud_Id'])
        obj = StudentSerializers(y,data = x)
        if obj.is_valid():
            obj.save()
            return JsonResponse("Data successfully updated!",safe=False)
        return JsonResponse("Invalid Data.",safe = False)
    elif request.method == 'DELETE':
        obj = Student_Db.objects.get(Stud_Id = id)
        obj.delete()
        return JsonResponse("Data removed!",safe=False)
@csrf_exempt
def save_image(request):
    img = request.FILES['profile']
    obj = default_storage.save(img.name,img)
    return JsonResponse(obj,safe=False)


# Create your views here.
