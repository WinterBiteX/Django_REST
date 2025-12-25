from django.db import models


class EmployeeDb(models.Model):
    Emp_Id = models.AutoField(primary_key = True)
    Emp_Name = models.CharField(max_length=100,null = True)
    Place = models.CharField(max_length=100,null = True)
    Company = models.CharField(max_length=100,null = True)

class JobDb(models.Model):
    Job_Id = models.AutoField(primary_key = True)
    Job_Title = models.CharField(max_length=100,null = True)
    Description = models.CharField(max_length=100,null = True)
    Salary = models.IntegerField()
    Qualification = models.CharField(max_length=100,null = True)
    Experience = models.CharField(max_length=100,null = True)


# Create your models here.
