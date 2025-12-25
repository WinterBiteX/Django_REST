from rest_framework import serializers
from NewApp.models import EmployeeDb,JobDb


class EmployeeSerializers(serializers.ModelSerializer):
    class Meta:
        model = EmployeeDb
        fields = (
            'Emp_Id',
            'Emp_Name',
            'Place',
            'Company'
        )

class JobSerializers(serializers.ModelSerializer):
    class Meta:
        model = JobDb
        fields = (
            'Job_Id',
            'Job_Title',
            'Description',
            'Salary',
            'Qualification',
            'Experience'
        )

