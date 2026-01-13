from django.db import models
from Guest.models import *

# Create your models here.
class tbl_complaint(models.Model):
    complaint_title = models.CharField(max_length=50)
    complaint_content=models.CharField(max_length=100)
    complaint_reply=models.CharField(max_length=50,null=True)
    complaint_status=models.IntegerField(default=0)
    complaint_date=models.DateField(auto_now_add=True)
    user_id=models.ForeignKey(tbl_user,on_delete=models.CASCADE)