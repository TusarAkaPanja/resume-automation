from django.urls import path
from .views import CandidateDetailsAPIView

urlpatterns = [
    path('candidate-details/', CandidateDetailsAPIView.as_view(), name='candidate-details-api'),
]