from django.contrib import admin   # admin panel asboblari
from .models import Vehicle, Report        # . = "shu app'ning ichidan", ya'ni reports/models.py dan Vehicle'ni ol

admin.site.register(Vehicle)       # admin'ga: "Vehicle jadvalini ham ko'rsat"
admin.site.register(Report)