from rest_framework import serializers
from EmpApp.models import Employee_Db



class EmployeeSerializers(serializers.ModelSerializer):
    class Meta:
        model = Employee_Db
        fields = "__all__"
        read_only_fields = ["id"]
