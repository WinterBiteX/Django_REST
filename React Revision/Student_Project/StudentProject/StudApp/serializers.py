from rest_framework import serializers
from StudApp.models import Student_Db



class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Student_Db
        fields = "__all__"

        read_only_fields = ['id']


