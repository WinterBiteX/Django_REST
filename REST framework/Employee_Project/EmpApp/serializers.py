from rest_framework import serializers
from EmpApp.models import Employee_Db,Job_Db

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee_Db
        fields = (
            "Emp_Id",
            "Emp_Name",
            "Place",
            "Company"
        )

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job_Db
        fields = (
            "Job_Id",
            "Job_Title",
            "Description",
            "Salary",
            "Qualification",
            "Exp"
        )

