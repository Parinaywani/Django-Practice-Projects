from enum import unique
from django.db import models

# Create your models here.
class Student(models.Model): # name of the class is the name of the table
    #fields
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    # enrollment_date = models.DateField(auto_now_add=True)
    city=models.CharField(max_length=100,default=None)
      
    def __str__(self):
        return self.name
        
