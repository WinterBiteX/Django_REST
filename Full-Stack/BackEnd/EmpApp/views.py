from django.shortcuts import render
from EmpApp.models import Employee_Db
from EmpApp.serializers import EmployeeSerializers
from rest_framework import viewsets


class EmployeeViewSets(viewsets.ModelViewSet):
    serializer_class = EmployeeSerializers
    queryset = Employee_Db.objects.all()
    model = Employee_Db

# Create your views here.
