# Forge Demo API

A simple demo project inspired by Forge-01, built with Django REST Framework.

This project demonstrates a resume-to-job matching backend with:

- JWT authentication
- public Swagger documentation
- resume analysis job creation
- structured result output
- user-based job isolation
- simple mock analysis for demo purposes

---

# Features

- Register with email and password
- Login and receive JWT access/refresh tokens
- Get current authenticated user
- Create a resume analysis job
- List your own jobs
- Retrieve details of a specific job
- Public Swagger UI for testing endpoints
- Mock analysis result with:
  - match score
  - match level
  - ready to apply status
  - matching skills
  - missing skills
  - summary
  - suggestions
  - job logs

---

# Tech Stack

- Python
- Django
- Django REST Framework
- Simple JWT
- drf-spectacular (Swagger/OpenAPI)
- SQLite
- django-cors-headers

---

# Project Structure

```text
forge-demo/
├── accounts/
├── jobs/
├── config/
├── media/
├── manage.py
├── requirements.txt
└── README.md