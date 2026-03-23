from django.urls import path

from .views import (
    ResumeAnalysisJobCreateView,
    ResumeAnalysisJobListView,
    ResumeAnalysisJobDetailView,
)

urlpatterns = [
    path("", ResumeAnalysisJobListView.as_view(), name="job-list"),
    path("create/", ResumeAnalysisJobCreateView.as_view(), name="job-create"),
    path("<uuid:id>/", ResumeAnalysisJobDetailView.as_view(), name="job-detail"),
]