from django.db import models

# Create your models here.
class school(models.Model):
    scl_id=models.IntegerField(unique=True)
    scl_name=models.CharField(max_length=50)
    scl_headmaster=models.CharField(max_length=30)
    
