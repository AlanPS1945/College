from django.db import models

# Create your models here.
class Course(models.Model):
    coursename=models.CharField(max_length=255) 
    fees=models.IntegerField(null=True)
    
class Student(models.Model):
    course=models.ForeignKey(Course,on_delete=models.CASCADE,null=True)
    studentname=models.CharField(max_length=255)
    address=models.CharField(max_length=255) 
    age=models.IntegerField()
    joiningdate=models.DateField()
