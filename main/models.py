from django.db import models
 
class  kinter(models.Model):
    nomi=models.CharField(max_length=100)
    tittle=models.TextField()
    data=models.DateTimeField(auto_now_add=True)
    sana=models.DateTimeField(auto_now_add=True)

class classes(models.Model):
    img=models.ImageField(upload_to='media/')
    name=models.CharField(max_length=210) 
    star_t=models.CharField(max_length=100)
    end_t=models.CharField(max_length=100)
    title=models.TextField()
    size=models.CharField(max_length=120)
    years=models.CharField(max_length=120)
    FEE=models.FloatField()


class Icon(models.Model):
     text=models.CharField(max_length=100)
     title=models.TextField()

class Product(models.Model):
     img=models.ImageField(upload_to='media/')
     name=models.CharField(max_length=100)
     knt=models.CharField(max_length=100)
     

class Lete(models.Model):
    img=models.ImageField(upload_to='media/')
    by=models.CharField(max_length=190)
    data=models.CharField(max_length=80)
    title=models.TextField()

class Teachers(models.Model):
    img=models.ImageField(upload_to='media/')
    name=models.CharField(max_length=120)
    lessons=models.CharField(max_length=90)

class Talants(models.Model):
    img=models.ImageField(upload_to='media/')
    talants=models.CharField(max_length=100)
    t_start=models.CharField(max_length=40)
    t_end=models.CharField(max_length=40)
    title=models.TextField()
    size=models.CharField(max_length=60)
    year=models.CharField(max_length=60)
    FEE=models.FloatField()
    

class shop(models.Model):
     img=models.ImageField(upload_to='media/')
     name_s=models.CharField(max_length=100)
     price=models.FloatField()

class total(models.Model):
    img=models.ImageField(upload_to='madeia/')
    name=models.CharField(max_length=100)
    price=models.FloatField()
    total=models.FloatField()