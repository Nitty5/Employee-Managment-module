from django.urls import path
from django.shortcuts import render
from .views import RegisterView, ProfileView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('login/', lambda request: render(request, 'accounts/login.html'), name='login'),
    path('register/', lambda request: render(request, 'accounts/register.html'), name='register'),
    path('forms-page/', lambda request: render(request, 'forms.html')),

    # ---------- API ----------
    path('api/register/',RegisterView.as_view(), name='api-register'),
    path('api/login/', TokenObtainPairView.as_view(), name='api-login'),

    path('token/refresh/', TokenRefreshView.as_view()),
    path('profile/', ProfileView.as_view()),
]