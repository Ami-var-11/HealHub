from django.urls import path
from .views import (
    AppointmentCreateView, 
    AppointmentListView, 
    UpcomingAppointmentView, 
    book_appointment_view,
    appointment_success_view,
    upcoming_appointments_page,
    upcoming_appointments_api,
)

urlpatterns = [
    path('api/appointments/create/', AppointmentCreateView.as_view(), name='appointment-create'),
    path('list/', AppointmentListView.as_view(), name='appointment-list'),
    path('book/', book_appointment_view, name='book-appointment'),
    path('success/', appointment_success_view, name='appointment-success'),
    
    # Frontend page (HTML template)
    path("upcoming/", upcoming_appointments_page, name="upcoming_appointments"),
    # API views
    path("api/upcoming/", upcoming_appointments_api, name="upcoming_appointments_api"),
    path("api/upcoming/next/", UpcomingAppointmentView.as_view(), name="upcoming-next"),
]
