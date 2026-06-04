from django.shortcuts import render

# Create your views here.
from rest_framework import generics, permissions
from .models import ChatMessage
from .serializers import ChatMessageSerializer
from django.utils.timezone import now

class ChatMessageCreateView(generics.CreateAPIView):
    queryset = ChatMessage.objects.all()
    serializer_class = ChatMessageSerializer
    permission_classes = [permissions.IsAuthenticated]

class ChatMessageListView(generics.ListAPIView):
    serializer_class = ChatMessageSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        appointment_id = self.request.query_params.get('appointment_id')
        return ChatMessage.objects.filter(appointment_id=appointment_id).order_by('timestamp')

from django.shortcuts import render, get_object_or_404
from appointments.models import Appointment
from django.contrib.auth.decorators import login_required

@login_required
def chat_room_view(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)

    # Optional: verify that user is involved in the appointment
    if request.user != appointment.patient and request.user != appointment.doctor:
        return render(request, 'unauthorized.html')

    return render(request, 'chat_room.html', {
        'appointment': appointment,
        'doctor_name': appointment.doctor.get_full_name(),
        'patient_name': appointment.patient.get_full_name(),
        'user': request.user,
    })
