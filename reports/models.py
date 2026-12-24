from django.db import models

class Vehicle(models.Model):    
    plate = models.CharField(max_length=15,unique=True,)
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["plate"] 

    def __str__(self):
        return f"{self.plate} ({self.name})"