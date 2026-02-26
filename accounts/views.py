from django.shortcuts import render
from rest_framework import generics
from .serializers import RegisterSerializer
from rest_framework.permissions import AllowAny


# endpoint used to register a new user
class RegisterView(generics.CreateAPIView):
    """Create a new Django User.  No authentication required."""

    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


from rest_framework_simplejwt.views import TokenObtainPairView

class MyTokenObtainPairView(TokenObtainPairView):
    permission_classes = [AllowAny]
