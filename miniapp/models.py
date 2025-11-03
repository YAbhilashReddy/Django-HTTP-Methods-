from django.db import models

# Create your models here.

class minipro(models.Model):
    name = models.CharField(max_length = 20 , null=True)
    userid = models.IntegerField(null = True)
    location = models.CharField(max_length = 40 , null=True)
    branch = models.CharField(max_length = 10 , null = True)


