from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    year = models.IntegerField()
    available = models.BooleanField(default=True)
    genre = models.CharField(max_length=100, default='Unknown')

# Create your models here.
