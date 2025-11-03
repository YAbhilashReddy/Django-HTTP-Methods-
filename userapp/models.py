from django.db import models

# Create your models here.

class MyUser(models.Model):
    email = models.CharField(max_length=40 , null=True)
    password = models.CharField(max_length=8 , null=True)