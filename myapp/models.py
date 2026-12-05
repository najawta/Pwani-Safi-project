from django.db import models
from pip._internal import locations
from rest_framework import status


# Create your models here.
class Report(models.Model):
    LOCATIONS = [
        ("lamu_old_town", "Lamu Old Town"),
        ("shela", "Shela"),
        ("wiyoni", "Wiyoni"),
    ]
    STATUS = [
        ("reported", "Reported"),
        ("in_progress", "In progress"),
        ("cleaned", "Cleaned"),
    ]


    location=models.CharField(max_length=30, choices=LOCATIONS)
    description=models.TextField()
    photo=models.ImageField(upload_to="reports/")
    status=models.CharField(max_length=20,choices=STATUS,default="reported")
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
         return f"{self.id}-{self.location}"






