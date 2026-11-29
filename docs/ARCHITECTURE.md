# CivicTrack – System Architecture

## 1. Overview

CivicTrack is an AI-powered public service request management platform that combines full-stack web development, data analytics, machine learning, and Generative AI.

The system is organized into five major components:

1. Frontend application
2. Backend REST API
3. Operational MySQL database
4. Analytics and ETL pipeline
5. Machine Learning and Generative AI services

## 2. High-Level Architecture

```mermaid
flowchart TB
    Citizen[Citizen]
    Staff[Staff]
    Admin[Administrator]

    Frontend[React + Vite Frontend]
    API[FastAPI Backend]
    DB[(MySQL Operational Database)]

    Analytics[Python Analytics and ETL]
    AnalyticsDB[(Analytics Database)]
    Dashboard[Streamlit Dashboard]

    ML[Machine Learning Service]
    RAG[RAG Assistant]
    Gemini[Google Gemini API]

    Citizen --> Frontend
    Staff --> Frontend
    Admin --> Frontend

    Frontend --> API
    API --> DB

    DB --> Analytics
    Analytics --> AnalyticsDB
    AnalyticsDB --> Dashboard

    API --> ML
    API --> RAG
    RAG --> Gemini
```

## 3. Frontend Architecture

**Technology:** React, Vite, JavaScript, Axios, React Router, Recharts.

The frontend provides role-based interfaces for citizens, staff, and administrators.

Main source directories:

- `frontend/src/pages/` – Application pages.
- `frontend/src/components/` – Reusable UI components.
- `frontend/src/services/` – API communication.
- `frontend/src/context/` – Shared application context.
- `frontend/src/assets/` – Static assets.

### Responsibilities

- User registration and login.
- Complaint submission and tracking.
- Staff complaint management.
- Administrator operations.
- Analytics visualization.
- AI assistant interaction.

The frontend communicates with the backend through HTTP API requests.

## 4. Backend Architecture

**Technology:** Python and FastAPI.

The backend handles application business logic and communication with the database.

Main source directories:

- `backend/app/routes/` – API endpoints.
- `backend/app/models/` – Database models.
- `backend/app/schemas/` – Request and response validation.
- `backend/app/services/` – Business logic.
- `backend/app/middleware/` – Request middleware.
- `backend/app/config/` – Application configuration.
- `backend/app/utils/` – Shared utilities.
- `backend/app/knowledge_base/` – RAG knowledge base.

### Responsibilities

- Authentication and authorization.
- Complaint management.
- Staff assignment and status updates.
- Attachment management.
- Analytics API operations.
- ML prediction integration.
- GenAI assistant integration.

## 5. Database Architecture

**Technology:** MySQL.

CivicTrack uses two databases:

### Operational Database

`civictrack_db`

Stores application information, including:

- User and role information.
- Departments and complaint categories.
- Complaint records.
- Staff assignments.
- Complaint status history.
- Feedback.
- Attachments.

### Analytics Database

`civictrack_analytics`

Stores prepared analytical datasets and ETL outputs for reporting and dashboard analysis.

Keeping analytics data separate from the operational database helps organize reporting workloads.

## 6. Analytics and ETL Architecture

**Technology:** Python, Pandas, NumPy, SQLAlchemy, Plotly, and Streamlit.

The ETL pipeline follows three stages:

### Extract
Retrieve source information from the operational MySQL database.

### Transform
- Clean and prepare datasets.
- Handle missing values.
- Check duplicate records.
- Prepare analytical metrics.
- Generate reporting datasets.

### Load
Store transformed datasets in the analytics database.

### Dashboard

The Streamlit dashboard presents:

- Complaint KPIs.
- Department performance.
- Monthly complaint trends.
- Staff workload.
- Resolution time analysis.
- SLA monitoring.
- Complaint category analysis.

## 7. Machine Learning Architecture

CivicTrack includes machine learning functionality for complaint priority prediction.

### Priority Prediction Workflow

1. Prepare historical complaint data.
2. Perform feature engineering.
3. Train and compare classification models.
4. Save the selected model.
5. Load the trained model through the backend service.
6. Generate predictions through the ML API integration.

### SLA Breach Prediction

An experimental classification model explores the possibility of predicting SLA breaches.

Its historical training data contains very few breach examples, so further data collection and evaluation are necessary before operational use.

## 8. Generative AI Architecture

**Technology:** Google Gemini API, TF-IDF, cosine similarity, and Retrieval-Augmented Generation.

The CivicTrack Assistant uses a local FAQ knowledge base to answer citizen questions.

### RAG Workflow

1. Citizen submits a question through the React frontend.
2. FastAPI receives the question.
3. The RAG service searches the local knowledge base.
4. TF-IDF and cosine similarity identify relevant information.
5. Relevant information is passed to Google Gemini.
6. Gemini generates a response based on the retrieved context.
7. The backend returns the answer to the frontend.

### Fallback Mechanism

If the Gemini service is unavailable or the API quota is exhausted, the application can return a locally generated knowledge-base answer when relevant information is available.

## 9. Authentication and Security

The backend uses:

- JWT-based authentication.
- Argon2 password hashing.
- Role-based access control.
- Environment variables for sensitive configuration.
- File upload validation.

Citizens can access only their own complaints, while staff and administrators have permissions according to their roles.

## 10. End-to-End Complaint Workflow

1. Citizen registers and logs in.
2. Citizen submits a public service complaint.
3. Backend validates and stores the complaint.
4. Staff member receives an assigned complaint.
5. Staff updates the complaint status.
6. Staff uploads resolution evidence when applicable.
7. Citizen tracks the complaint progress.
8. Citizen can provide feedback after resolution.
9. Complaint data becomes available for analytics and reporting.

## 11. Deployment Architecture

The application currently supports local development.

Production deployment is planned and will require:

- Frontend hosting.
- Backend API hosting.
- Production MySQL database.
- Environment variable configuration.
- Secure API communication.
- Production logging and monitoring.

---

**Project:** CivicTrack – AI-Powered Smart Public Service Request & Operations Analytics Platform

**Author:** Amisha Rathod