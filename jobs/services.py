from .models import JobStatus, JobLog


def add_job_log(job, message: str):
    JobLog.objects.create(job=job, message=message)


def build_mock_analysis(job):
    description = (job.job_description or "").lower()

    skill_map = {
        "python": "Python",
        "django": "Django",
        "rest": "REST API",
        "api": "API Design",
        "postgresql": "PostgreSQL",
        "postgres": "PostgreSQL",
        "celery": "Celery",
        "redis": "Redis",
        "docker": "Docker",
        "jwt": "JWT Authentication",
    }

    detected_skills = []
    for keyword, label in skill_map.items():
        if keyword in description and label not in detected_skills:
            detected_skills.append(label)

    default_resume_skills = [
        "Python",
        "Django",
        "REST API",
        "PostgreSQL",
        "JWT Authentication",
    ]

    matching_skills = [skill for skill in detected_skills if skill in default_resume_skills]
    missing_skills = [skill for skill in detected_skills if skill not in default_resume_skills]

    if not detected_skills:
        matching_skills = ["Python", "Django"]
        missing_skills = ["Celery", "Redis", "Docker"]

    base_score = 45
    score = base_score + (len(matching_skills) * 12) - (len(missing_skills) * 4)
    score = max(35, min(score, 96))

    if score >= 80:
        match_level = "Strong"
        ready_to_apply = True
        ready_to_apply_reason = "The resume matches most important requirements and looks strong enough for application."
    elif score >= 65:
        match_level = "Good"
        ready_to_apply = False
        ready_to_apply_reason = "The resume is promising but still misses some important points that should be improved."
    else:
        match_level = "Weak"
        ready_to_apply = False
        ready_to_apply_reason = "The resume currently misses too many relevant requirements for this role."

    summary = (
        f"The resume shows alignment with {len(matching_skills)} important skill(s) "
        f"and misses {len(missing_skills)} skill(s) from the job description."
    )

    suggestions = []
    if "Celery" in missing_skills:
        suggestions.append("Add a project bullet showing Celery-based background job processing.")
    if "Redis" in missing_skills:
        suggestions.append("Mention Redis usage for caching, queues, or async workflows.")
    if "Docker" in missing_skills:
        suggestions.append("Highlight Docker-based local development or deployment experience.")
    if "PostgreSQL" in missing_skills:
        suggestions.append("Add stronger evidence of PostgreSQL schema or query experience.")
    if not suggestions:
        suggestions.append("Tailor project bullets to directly mirror the language of the target job description.")
        suggestions.append("Keep measurable backend achievements visible near the top of the resume.")

    return {
        "match_score": score,
        "match_level": match_level,
        "ready_to_apply": ready_to_apply,
        "ready_to_apply_reason": ready_to_apply_reason,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "summary": summary,
        "suggestions": suggestions,
    }


def process_resume_analysis_job(job):
    job.status = JobStatus.PROCESSING
    job.error_message = ""
    job.save(update_fields=["status", "error_message", "updated_at"])
    add_job_log(job, "Job moved to processing")

    try:
        add_job_log(job, "Reading resume file")
        add_job_log(job, "Parsing job description")
        add_job_log(job, "Building mock analysis result")

        result = build_mock_analysis(job)

        job.result = result
        job.status = JobStatus.COMPLETED
        job.save(update_fields=["result", "status", "updated_at"])

        add_job_log(job, "Analysis completed successfully")

    except Exception as exc:
        job.status = JobStatus.FAILED
        job.error_message = str(exc)
        job.save(update_fields=["status", "error_message", "updated_at"])

        add_job_log(job, "Analysis failed")