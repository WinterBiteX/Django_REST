from django.shortcuts import render
from rest_framework import viewsets
from StudApp.models import Student_Db
from StudApp.serializers import StudentSerializers

class StudentViewSet(viewsets.ModelViewSet):
    serializer_class = StudentSerializers
    queryset = Student_Db.objects.all()
    model = Student_Db

# Create your views here.
