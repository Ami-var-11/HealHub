from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Appointment
from .models import DoctorProfile

admin.site.register(Appointment)
admin.site.register(DoctorProfile)