from rest_framework import serializers
from .models import VideoCall

class VideoCallSerializer(serializers.ModelSerializer):
    class Meta:
        model = VideoCall
        fields = ['id', 'appointment', 'meeting_link', 'created_at']
