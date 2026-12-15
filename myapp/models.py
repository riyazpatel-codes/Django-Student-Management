
from django.db import models
class Student(models.Model):
    name = models.CharField(max_length = 30)
    email = models.EmailField(max_length=40,unique=True,)
    contact = models.CharField(max_length=15,unique=True,)
    course = models.CharField(max_length=100)
    fees = models.IntegerField()

    def __str__(self):
        return self.name