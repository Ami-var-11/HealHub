from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class VideoCall(models.Model):
    appointment = models.OneToOneField('appointments.Appointment', on_delete=models.CASCADE)
    meeting_link = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Video call for {self.appointment}"
