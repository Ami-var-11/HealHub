from django.urls import path
from .views import VideoSessionView

urlpatterns = [
    path('create-session/', VideoSessionView.as_view(), name='video-session-create'),
]
