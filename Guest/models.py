from django.db import models
from Admin.models import *

class tbl_user(models.Model):
    user_name= models.CharField(max_length=60)
    user_email=models.CharField(max_length=50)
    user_contact=models.CharField(max_length=50)
    user_address=models.CharField(max_length=100)
    user_photo =models.FileField(upload_to="Assets/UserDocs/") 
    user_place= models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    user_password=models.CharField(max_length=30)
    user_status=models.IntegerField(default=0)
    
    