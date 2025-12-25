from django.db import models

class StudentDb(models.Model):
    Stud_Id = models.AutoField(primary_key = True)
    Name = models.CharField(max_length=100,null = True)
    Age = models.IntegerField(null = True)
    Place = models.CharField(max_length=100,null = True)
    Course = models.CharField(max_length=100,null = True)
    ProfileImage = models.CharField(max_length=100)

# Create your models here.
