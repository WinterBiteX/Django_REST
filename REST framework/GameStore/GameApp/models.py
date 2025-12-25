from django.db import models


class GameStore_Db(models.Model):
    Game_Id = models.AutoField(primary_key = True)
    Game_Name = models.CharField(max_length=100,null=True)
    Genre = models.CharField(max_length=100,null=True)
    Price = models.IntegerField(null=True)
    Release_Date = models.DateField()

# Create your models here.
