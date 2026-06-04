from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Appointment(models.Model):
    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='doctor_appointments')
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, choices=[('Pending', 'Pending'), ('Confirmed', 'Confirmed'), ('Completed', 'Completed')], default='Pending')

    def __str__(self):
        return f"Appointment of {self.patient.username} with {self.doctor.username} on {self.date} at {self.time}"

# doctors/models.py (you can also put this in appointments/models.py if no separate app)

from django.db import models
from django.contrib.auth.models import User

class DoctorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='doctorprofile')
    specialty = models.CharField(max_length=100)
    education = models.TextField()
    experience = models.PositiveIntegerField(help_text="Years of experience")
    surgeries = models.PositiveIntegerField(help_text="Number of surgeries done")
    location = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.specialty}"
