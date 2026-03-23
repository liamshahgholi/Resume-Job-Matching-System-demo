from rest_framework import serializers

from .models import ResumeAnalysisJob, JobLog, JobStatus


class JobLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobLog
        fields = ("id", "message", "created_at")


class ResumeAnalysisJobCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResumeAnalysisJob
        fields = ("id", "resume_file", "job_title", "job_description")
        read_only_fields = ("id",)

    def create(self, validated_data):
        return ResumeAnalysisJob.objects.create(
            user=self.context["request"].user,
            status=JobStatus.QUEUED,
            **validated_data
        )


class ResumeAnalysisJobListSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source="get_status_display", read_only=True)
    match_score = serializers.SerializerMethodField()
    match_level = serializers.SerializerMethodField()
    ready_to_apply = serializers.SerializerMethodField()

    class Meta:
        model = ResumeAnalysisJob
        fields = (
            "id",
            "job_title",
            "status",
            "status_display",
            "match_score",
            "match_level",
            "ready_to_apply",
            "created_at",
            "updated_at",
        )

    def get_match_score(self, obj):
        return obj.result.get("match_score")

    def get_match_level(self, obj):
        return obj.result.get("match_level")

    def get_ready_to_apply(self, obj):
        return obj.result.get("ready_to_apply")


class ResumeAnalysisJobDetailSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source="get_status_display", read_only=True)
    match_score = serializers.SerializerMethodField()
    match_level = serializers.SerializerMethodField()
    ready_to_apply = serializers.SerializerMethodField()
    ready_to_apply_reason = serializers.SerializerMethodField()
    matching_skills = serializers.SerializerMethodField()
    missing_skills = serializers.SerializerMethodField()
    summary = serializers.SerializerMethodField()
    suggestions = serializers.SerializerMethodField()
    logs = JobLogSerializer(many=True, read_only=True)

    class Meta:
        model = ResumeAnalysisJob
        fields = (
            "id",
            "job_title",
            "job_description",
            "resume_file",
            "status",
            "status_display",
            "match_score",
            "match_level",
            "ready_to_apply",
            "ready_to_apply_reason",
            "matching_skills",
            "missing_skills",
            "summary",
            "suggestions",
            "error_message",
            "logs",
            "created_at",
            "updated_at",
        )

    def get_match_score(self, obj):
        return obj.result.get("match_score")

    def get_match_level(self, obj):
        return obj.result.get("match_level")

    def get_ready_to_apply(self, obj):
        return obj.result.get("ready_to_apply")

    def get_ready_to_apply_reason(self, obj):
        return obj.result.get("ready_to_apply_reason")

    def get_matching_skills(self, obj):
        return obj.result.get("matching_skills", [])

    def get_missing_skills(self, obj):
        return obj.result.get("missing_skills", [])

    def get_summary(self, obj):
        return obj.result.get("summary")

    def get_suggestions(self, obj):
        return obj.result.get("suggestions", [])