# HNG Backend Stage 0 Task

This is a Django REST Framework API that integrates with the Genderize API to classify names by gender.

## Endpoint

GET /api/classify?name={name}

### Success Response (200 OK)
```json
{
  "status": "success",
  "data": {
    "name": "john",
    "gender": "male",
    "probability": 0.99,
    "sample_size": 1234,
    "is_confident": true,
    "processed_at": "2026-04-01T12:00:00Z"
  }
}
```

### Error Responses
- 400 Bad Request: Missing or empty name parameter
- 422 Unprocessable Entity: name is not a string
- 502 Bad Gateway: Upstream or server failure
- 200 OK with error status: No prediction available

## Setup

1. Clone the repo
2. Create virtual environment: `python -m venv .venv`
3. Activate: `.venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Run server: `python manage.py runserver`

## Deployment

Deploy to Heroku, Railway, or similar platform.

Set ALLOWED_HOSTS to your domain.

## Requirements

- Django
- Django REST Framework
- requests
- django-cors-headers