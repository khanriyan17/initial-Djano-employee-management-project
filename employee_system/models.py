from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=200)
    age = models.PositiveIntegerField()
    email = models.EmailField(unique=True)
    address = models.TextField(help_text="Enter Address")
    
    def __str__(self):
        return self.name
