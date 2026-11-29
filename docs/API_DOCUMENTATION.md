# CivicTrack – API Documentation

## 1. Overview

CivicTrack provides a REST API built with FastAPI. The API connects the React frontend with the backend services and MySQL database.

The backend handles authentication, complaint management, staff operations, attachments, analytics, and AI assistant requests.

**Base URL (local development):**

```text
http://127.0.0.1:8000
```

**Interactive API documentation:**

```text
http://127.0.0.1:8000/docs
```

FastAPI automatically generates interactive Swagger documentation from the registered API routes.

## 2. Technology

- FastAPI – REST API framework
- Python – Backend programming language
- SQLAlchemy – Database ORM
- MySQL – Application database
- PyJWT – Token-based authentication
- Pydantic – Request and response validation
- Google GenAI SDK – Gemini integration

## 3. API Modules

The backend organizes its API functionality into the following modules.

| Module | Responsibility |
|---|---|
| Authentication | User registration, login, and authentication |
| Department | Department-related operations |
| Category | Complaint category management |
| Location | Location-related operations |
| Service Request | Complaint creation, retrieval, and management |
| Assignment | Assigning complaints to staff members |
| Status History | Tracking complaint status changes |
| Feedback | Managing citizen feedback |
| Attachment | Uploading and downloading complaint files |
| Analytics | Providing complaint and operational analytics |
| RAG Assistant | Answering citizen questions using retrieved information and Gemini |

## 4. Authentication and Authorization

CivicTrack supports three user roles:

- Citizen
- Staff
- Admin

The backend uses token-based authentication.

- Users authenticate through the login functionality.
- The backend issues an access token after successful authentication.
- Protected API requests require valid authentication.
- Role-based authorization restricts access to relevant operations.
- Citizens should only access their own complaint information.

The frontend stores the access token in browser local storage using the key `civictrack_access_token`.

## 5. Complaint Management API

The complaint management functionality supports:

- Submitting a new complaint.
- Retrieving complaint information.
- Viewing complaint details.
- Tracking complaint status.
- Managing complaint assignments.
- Recording complaint status history.
- Supporting complaint cancellation where permitted.

## 6. Staff and Admin API

Administrative and staff operations include:

**Admin operations**
- Managing staff accounts.
- Activating and deactivating staff accounts.
- Assigning complaints to staff members.
- Viewing operational analytics.

**Staff operations**
- Viewing assigned complaints.
- Updating complaint statuses.
- Uploading resolution evidence.
- Maintaining complaint progress records.

## 7. Attachment API

The attachment functionality supports complaint photos and resolution evidence.

Supported formats:

- JPG
- JPEG
- PNG

Maximum file size: 5 MB.

The backend validates uploaded files and provides functionality for downloading stored attachments.

## 8. Analytics API

The analytics module provides data for monitoring complaint operations.

Analytics include:

- Complaint statistics.
- Department-level summaries.
- Monthly complaint trends.
- Staff workload.
- Complaint resolution metrics.
- SLA monitoring.

## 9. AI Assistant API

The RAG Assistant provides a question-answering service for citizens.

**Known endpoint:**

```http
POST /rag/ask
```

The endpoint requires authentication.

The assistant:
1. Receives a citizen's question.
2. Checks the local FAQ knowledge base.
3. Retrieves relevant information using TF-IDF and cosine similarity.
4. Uses the retrieved context with Google Gemini when appropriate.
5. Provides a local fallback response when the Gemini service is unavailable.

## 10. Request and Response Handling

The API uses standard HTTP methods according to the operation:

| Method | Typical purpose |
|---|---|
| GET | Retrieve information |
| POST | Create records or submit requests |
| PUT / PATCH | Update existing information |
| DELETE | Delete records where supported |

The backend uses Pydantic schemas to validate incoming data and structure API responses.

HTTP status codes communicate whether requests succeeded or failed. Exact response codes depend on the individual endpoint.

## 11. Running and Exploring the API

Start the backend:

```powershell
cd E:\CivicTrack\backend
.\venv314\Scripts\Activate.ps1
python -m uvicorn app.main:app --reload
```

Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

Swagger UI allows developers to:

- Explore registered API endpoints.
- Review request parameters and schemas.
- Authenticate and test protected endpoints.
- Inspect API responses.

**Important:** The exact endpoint paths, request schemas, and response examples should be taken from the running Swagger documentation. This document describes the API modules and known functionality without assuming unverified endpoint paths.

## 12. Summary

The CivicTrack REST API provides the backend services required by the React application. Its modular structure separates authentication, complaint operations, staff management, analytics, attachments, and AI-assisted citizen support.