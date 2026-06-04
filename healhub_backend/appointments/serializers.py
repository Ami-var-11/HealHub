from rest_framework import serializers
from .models import Appointment, DoctorProfile
from django.contrib.auth.models import User

class DoctorProfileSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()
    id = serializers.IntegerField(source='user.id', read_only=True)

    class Meta:
        model = DoctorProfile
        fields = ['id', 'name', 'specialty', 'education', 'experience', 'surgeries', 'location']

    def get_name(self, obj):
        return obj.user.get_full_name()


class AppointmentSerializer(serializers.ModelSerializer):
    doctor = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    doctor_name = serializers.CharField(source='doctor.get_full_name', read_only=True)
    specialty = serializers.CharField(source='doctor.doctorprofile.specialty', read_only=True)

    class Meta:
        model = Appointment
        fields = ['id', 'doctor', 'doctor_name', 'specialty', 'date', 'time']



    # Optional: If you want doctor info embedded with appointment
    def get_doctor_profile(self, obj):
        profile = getattr(obj.doctor, 'doctorprofile', None)
        if profile:
            return DoctorProfileSerializer(profile).data
        return None
