from django.contrib import admin

from .models import ResumeAnalysisJob, JobLog


class JobLogInline(admin.TabularInline):
    model = JobLog
    extra = 0
    readonly_fields = ("message", "created_at")


@admin.register(ResumeAnalysisJob)
class ResumeAnalysisJobAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "job_title",
        "status",
        "created_at",
        "updated_at",
    )
    list_filter = ("status", "created_at")
    search_fields = ("id", "user__email", "job_title")
    readonly_fields = ("id", "created_at", "updated_at", "result", "error_message")
    inlines = [JobLogInline]


@admin.register(JobLog)
class JobLogAdmin(admin.ModelAdmin):
    list_display = ("id", "job", "message", "created_at")
    list_filter = ("created_at",)
    search_fields = ("job__id", "message")
    readonly_fields = ("created_at",)