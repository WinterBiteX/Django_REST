from django.shortcuts import render
from django.http.response import JsonResponse
from GameApp.models import GameStore_Db
from GameApp.serializers import GameStoreSerializers
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def GameAPI(request,id = 0):
    if request.method == "GET":
        x = GameStore_Db.objects.all()
        obj = GameStoreSerializers(x,many=True)
        return JsonResponse(obj.data,safe=False)
    elif request.method == "POST":
        x = JSONParser().parse(request)
        obj = GameStoreSerializers(data = x)
        if obj.is_valid():
            obj.save()
            return JsonResponse("Data saved successfully....",safe=False)
        return JsonResponse("Invalid valid data.",safe=False)
    elif request.method =="PUT":
        x = JSONParser().parse(request)
        y = GameStore_Db.objects.get(Game_Id = x['Game_Id'])
        obj = GameStoreSerializers(y,data = x)
        if obj.is_valid():
            obj.save()
            return JsonResponse("Data saved successfully....",safe = False)
        return JsonResponse("Invalid data...")
    elif request.method == "DELETE":
        obj = GameStore_Db.objects.get(Game_Id = id)
        obj.delete()
        return JsonResponse("Data deleted Successfully....",safe=False)



# Create your views here.
