from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.utils.timezone import now
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, get_object_or_404
 
from .models import Appointment, DoctorProfile
from .serializers import AppointmentSerializer

# Create Appointment (API)
class AppointmentCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        serializer = AppointmentSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save(patient=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# List all appointments for the current user (API)
class AppointmentListView(generics.ListAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Appointment.objects.filter(patient=self.request.user).order_by('date', 'time')

# Get next upcoming appointment (API)
class UpcomingAppointmentView(generics.RetrieveAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return Appointment.objects.filter(patient=self.request.user, date__gte=now().date()).order_by('date', 'time').first()

# Render appointment booking page with doctor details
from django.http import HttpResponseBadRequest, Http404

@login_required
def book_appointment_view(request):
    doctor_id = request.GET.get('doctor_id')
    
    if not doctor_id:
        return HttpResponseBadRequest("Missing doctor_id in URL. Example: /appointments/book/?doctor_id=2")

    try:
        doctor = User.objects.get(id=doctor_id)
    except User.DoesNotExist:
        raise Http404("Doctor not found.")
    
    return render(request, 'appointment.html', {'doctor': doctor})


from django.shortcuts import render

def appointment_success_view(request):
    return render(request, 'appointments/success.html')
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator

from django.shortcuts import redirect

@login_required
def upcoming_appointments_page(request):
    appointments = Appointment.objects.filter(patient=request.user).order_by("date", "time")
    if not appointments.exists():
        return redirect('book-appointment')  # or your desired page to start booking
    return render(request, "appointments/upcoming.html", {"appointments": appointments})


from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Appointment
from .serializers import AppointmentSerializer
from datetime import datetime

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def upcoming_appointments_api(request):
    appointments = Appointment.objects.filter(patient=request.user, date__gte=datetime.today()).order_by('date', 'time')
    serializer = AppointmentSerializer(appointments, many=True)
    return Response(serializer.data)
