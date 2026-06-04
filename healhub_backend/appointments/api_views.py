from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models import Appointment
from .serializers import AppointmentSerializer
from django.contrib.auth.models import User
from datetime import date
from django.core.exceptions import ObjectDoesNotExist


class DoctorListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        doctors = User.objects.filter(doctorprofile__isnull=False)
        data = []

        for doctor in doctors:
            profile = doctor.doctorprofile
            data.append({
                'id': doctor.id,
                'name': doctor.get_full_name(),
                'specialty': profile.specialty,
                'education': profile.education,
                'experience': profile.experience,
                'surgeries_done': profile.surgeries_done,
                'location': profile.location
            })

        return Response(data, status=status.HTTP_200_OK)


class AppointmentCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = AppointmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(patient=request.user)
            return Response({"message": "Appointment booked successfully."}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AppointmentListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        appointments = Appointment.objects.filter(patient=request.user).order_by('-date', '-time')
        serializer = AppointmentSerializer(appointments, many=True)
        return Response(serializer.data)


class UpcomingAppointmentAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        appointments = Appointment.objects.filter(
            patient=request.user,
            date__gte=date.today()
        ).order_by('date', 'time')

        data = [
            {
                "id": appt.id,
                "doctor_name": appt.doctor.get_full_name(),
                "specialty": appt.doctor.doctorprofile.specialty if hasattr(appt.doctor, 'doctorprofile') else '',
                "date": appt.date.isoformat(),
                "time": appt.time.strftime("%H:%M"),
            }
            for appt in appointments
        ]

        return Response(data, status=status.HTTP_200_OK)
