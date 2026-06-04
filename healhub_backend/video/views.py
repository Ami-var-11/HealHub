from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
import uuid

class VideoSessionView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, format=None):
        session_id = str(uuid.uuid4())
        return Response({'session_id': session_id})
