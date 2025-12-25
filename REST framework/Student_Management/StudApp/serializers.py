from rest_framework import serializers
from StudApp.models import Student_Db

class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Student_Db
        fields = (
            'Stud_Id',
            'Name',
            'Age',
            'Place',
            'Course',
            'ProfileImage'
        )

