from django.db import models
from django.conf import settings

class Vehicle(models.Model):    
    plate = models.CharField(max_length=15, unique=True,)
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    class Meta:
        ordering = ["plate"] 

    def __str__(self):
        return f"{self.plate} ({self.name})"

class Report(models.Model):
    driver = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT,)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.PROTECT,)
    date = models.DateField()
    odometer_start = models.PositiveIntegerField()
    odometer_end = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        ordering = ["-date"]


    def __str__(self):
        return f"{self.date} - {self.driver} - {self.vehicle.plate}"