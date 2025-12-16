from django.db import models

# Create your models here.
class LoginTable(models.Model):
    username=models.CharField(max_length=80,null=True,blank=True)
    password=models.CharField(max_length=80,null=True,blank=True)
    usertype=models.CharField(max_length=80,null=True,blank=True)

class Investigatortable(models.Model):
    name=models.CharField(max_length=80,null=True,blank=True)
    phone=models.BigIntegerField(null=True,blank=True)
    email=models.CharField(max_length=80,null=True,blank=True)
    address=models.CharField(max_length=80,null=True,blank=True)
    rank=models.CharField(max_length=80,null=True,blank=True)
    photo=models.FileField(upload_to='investigator/',null=True,blank=True)
    LOGINID=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)
    investigator=models.IntegerField(null=True,blank=True)

class courttable(models.Model):
     name=models.CharField(max_length=80,null=True,blank=True)
     email=models.CharField(max_length=80,null=True,blank=True)
     phoneno=models.BigIntegerField(max_length=80,null=True,blank=True)
     address=models.CharField(max_length=80,null=True,blank=True)
     LOGINID=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)

class Crimetable(models.Model):
    typeofcrime=models.CharField(max_length=80,null=True,blank=True)
    crimeno=models.CharField(max_length=80,null=True,blank=True)
    status=models.CharField(max_length=80,null=True,blank=True)
    victim=models.CharField(max_length=90,null=True,blank=True)
    aquist=models.CharField(max_length=80,null=True,blank=True)
    report=models.FileField(null=True,blank=True)
    INVESTIGATORID=models.ForeignKey(Investigatortable,on_delete=models.CASCADE,null=True,blank=True)
    COURTID=models.ForeignKey(courttable,on_delete=models.CASCADE,null=True,blank=True)
class Evidencetable(models.Model):
    CRIMEID=models.ForeignKey(Crimetable,on_delete=models.CASCADE,null=True,blank=True)
    typeofcrime=models.CharField(max_length=80,null=True,blank=True)
    evidence=models.CharField(max_length=80,null=True,blank=True)
    aquist=models.CharField(max_length=80,null=True,blank=True)
    victim=models.CharField(max_length=80,null=True,blank=True)
    requeststatus=models.CharField(max_length=80,null=True,blank=True)



    
    
    