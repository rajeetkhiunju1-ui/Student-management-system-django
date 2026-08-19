from django.db import models
class Student(models.Model):
    name=models.CharField(max_length=60)
    age=models.IntegerField()
    email=models.EmailField(max_length=90)
    address=models.CharField(max_length=100)
    grade=models.CharField(max_length=100)
    