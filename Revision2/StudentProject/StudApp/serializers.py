from StudApp.models import StudentDb
from rest_framework import serializers


class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        model = StudentDb
        fields = (
            'Stud_Id',
            'Name',
            'Age',
            'Place',
            'Course',
            'ProfileImage',
        )
