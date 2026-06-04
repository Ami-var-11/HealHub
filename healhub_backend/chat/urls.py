from django.urls import path
from .views import ChatMessageCreateView, ChatMessageListView
from .views import chat_room_view

urlpatterns = [
    path('send/', ChatMessageCreateView.as_view(), name='chat-send'),
    path('messages/', ChatMessageListView.as_view(), name='chat-messages'),
    path('chat/<int:appointment_id>/', chat_room_view, name='chat_room'),
]
