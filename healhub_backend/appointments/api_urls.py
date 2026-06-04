# appointments/api_urls.py
from django.urls import path
from .api_views import DoctorListAPIView, AppointmentCreateAPIView, AppointmentListAPIView,UpcomingAppointmentAPIView

urlpatterns = [
    path('doctors/', DoctorListAPIView.as_view(), name='doctor-list'),
    path('create/', AppointmentCreateAPIView.as_view(), name='appointment-create-api'),
    path('my/', AppointmentListAPIView.as_view(), name='my-appointments'),
    path('api/appointments/upcoming/', UpcomingAppointmentAPIView.as_view(), name='api-upcoming-appointment'),
]
