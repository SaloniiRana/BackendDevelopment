from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    branch = models.CharField(max_length=50, default="CSE")

    def __str__(self):
        return self.name
