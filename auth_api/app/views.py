from django.shortcuts import render
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.tokens import RefreshToken

from app.serializers import UserSerializer


# Create your views here.

class RegisterApi(APIView):

    def post(self,request):
        serializer_instance=UserSerializer(data=request.data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)
class GetUser(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]
    def get(self, request):
        u = request.user
        serializer_instance = UserSerializer(u)
        return Response(serializer_instance.data, status=status.HTTP_200_OK)

class LogoutApi(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]
    def post(self, request):
        refresh_token=request.data['refresh']
        if (not(refresh_token)):
            return Response({'messsage':'refresh token is expired'})
        else:
            try:
                refresh_token=RefreshToken(refresh_token)
                refresh_token.blacklist()
                return Response({"message":"LOGOUT SUCCESSFULLY"},status=status.HTTP_200_OK)
            except:
                return Response({"message":"INVALID OR EXPIRED TOKEN"},status=status.HTTP_400_BAD_REQUEST)
