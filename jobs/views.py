from rest_framework import generics, permissions
from drf_spectacular.utils import extend_schema

from .models import ResumeAnalysisJob
from .serializers import (
    ResumeAnalysisJobCreateSerializer,
    ResumeAnalysisJobListSerializer,
    ResumeAnalysisJobDetailSerializer,
)
from .services import process_resume_analysis_job


@extend_schema(tags=["Jobs"])
class ResumeAnalysisJobCreateView(generics.CreateAPIView):
    serializer_class = ResumeAnalysisJobCreateSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        job = serializer.save()
        process_resume_analysis_job(job)


@extend_schema(tags=["Jobs"])
class ResumeAnalysisJobListView(generics.ListAPIView):
    serializer_class = ResumeAnalysisJobListSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ResumeAnalysisJob.objects.filter(user=self.request.user)


@extend_schema(tags=["Jobs"])
class ResumeAnalysisJobDetailView(generics.RetrieveAPIView):
    serializer_class = ResumeAnalysisJobDetailSerializer
    permission_classes = [permissions.IsAuthenticated]
    lookup_field = "id"

    def get_queryset(self):
        return ResumeAnalysisJob.objects.filter(user=self.request.user)