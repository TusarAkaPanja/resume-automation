from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .models import CandidateDetails
from .serializers import CandidateDetailsSerializer


class CandidateDetailsAPIView(APIView):
    permission_classes = [permissions.AllowAny]
    
    def get(self, request):
        """
        Get all candidate details
        """
        candidate_details = CandidateDetails.objects.all()
        serializer = CandidateDetailsSerializer(candidate_details, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        serializer = CandidateDetailsSerializer(data=request.data)
        
        if serializer.is_valid():
            # Validation is handled in the serializer
            # The serializer.validate() method ensures name and email are present
            candidate = serializer.save()
            return Response(
                CandidateDetailsSerializer(candidate).data,
                status=status.HTTP_201_CREATED
            )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)