from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from django.views.generic import TemplateView

from django.conf import settings
from django.conf.urls.static import static
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name="home.html"), name='home'),
    path('signup/', TemplateView.as_view(template_name='signup.html'), name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    

    # Template views (optional)
    path('appointments/', include('appointments.urls')),

    # DRF API views
    path('api/appointments/', include('appointments.api_urls')),
    path('api/chat/', include('chat.urls')),
    path('api/video/', include('video.urls')),

    # JWT token
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Browsable API login
    path('api/', include('rest_framework.urls')),
    path('auth/', include('djoser.urls')),  # user endpoints
    path('auth/', include('djoser.urls.jwt')),  # JWT endpoints
    path('', include('chat.urls')),
     
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)