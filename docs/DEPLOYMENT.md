# CivicTrack – Deployment Documentation

## 1. Overview

CivicTrack is a full-stack public service complaint management platform built with React, FastAPI, and MySQL.

This document explains how to configure and run CivicTrack locally and describes the preparation required before deploying it to a production environment.

The current development setup is local. Production deployment requires additional infrastructure and configuration.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Frontend | React and Vite |
| Backend | Python and FastAPI |
| Database | MySQL |
| ORM | SQLAlchemy |
| API Server | Uvicorn |
| Analytics | Python and Streamlit |
| Machine Learning | Scikit-learn |
| Generative AI | Google Gemini |

## 3. Prerequisites

Install the following software before setting up the project:

- Python
- Node.js and npm
- MySQL Server
- MySQL Workbench (recommended)
- Git
- Visual Studio Code (recommended)

## 4. Clone the Repository

Clone the GitHub repository:

```powershell
git clone https://github.com/amisharathod09/CivicTrack.git
cd CivicTrack
```

## 5. Backend Setup

Navigate to the backend directory:

```powershell
cd backend
```

Create and activate a Python virtual environment if one does not already exist:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install the backend dependencies using the project's dependency file when available:

```powershell
pip install -r requirements.txt
```

Configure the backend environment variables in the `.env` file.

The configuration includes the database connection and required authentication and AI service settings.

Start the FastAPI development server:

```powershell
python -m uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger API documentation:

```text
http://127.0.0.1:8000/docs
```

## 6. Frontend Setup

Open a separate PowerShell terminal and navigate to the project root:

```powershell
cd E:\CivicTrack
```

Install frontend dependencies:

```powershell
npm install
```

Start the Vite development server:

```powershell
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

## 7. Database Configuration

CivicTrack uses two MySQL databases:

- `civictrack_db` – operational application data.
- `civictrack_analytics` – processed analytical data.

Create and configure the required databases using the project's database SQL scripts.

Update the database connection settings in the backend environment configuration.

Do not commit real database passwords or credentials to GitHub.

## 8. Analytics Environment Setup

The analytics module uses a separate Python environment.

From the project root:

```powershell
cd E:\CivicTrack
```

Activate the analytics environment:

```powershell
.\analytics_venv\Scripts\Activate.ps1
```

Run the Streamlit dashboard:

```powershell
python -m streamlit run dashboard/app.py
```

The dashboard is intended for local analytics exploration in the current development setup.

## 9. Environment Variables and Secrets

Environment-specific configuration should be maintained outside the source code.

Important settings may include:

- Database host and port.
- Database name and credentials.
- Authentication secret key.
- Gemini API key.
- Other service configuration values.

A `.env.example` file should contain placeholder values that explain the required configuration.

The actual `.env` file must remain excluded from Git version control.

## 10. Production Deployment Preparation

Before deploying CivicTrack to a production environment, complete the following tasks:

### Backend
- Configure a production ASGI server setup.
- Disable development reload mode.
- Configure production environment variables.
- Use secure authentication secrets.
- Configure appropriate CORS origins.
- Add application logging and monitoring.

### Frontend
- Generate an optimized production build:

```powershell
npm run build
```

- Deploy the generated frontend build using a suitable static hosting service or web server.
- Configure the frontend API base URL for the production backend.

### Database
- Use a securely managed MySQL server.
- Configure database access permissions.
- Set up regular backups.
- Protect database credentials.
- Use encrypted connections where supported.

### AI and Machine Learning
- Store the Gemini API key securely.
- Monitor API usage and quotas.
- Validate machine learning models before production use.
- Monitor prediction quality over time.

### Security
- Use HTTPS.
- Protect authenticated endpoints.
- Validate user input and file uploads.
- Restrict access based on user roles.
- Avoid exposing sensitive information in logs or error messages.

## 11. Deployment Architecture

A possible production deployment architecture is:

```mermaid
flowchart TD
    A[Citizen / Staff / Admin Browser] --> B[Frontend Hosting]
    B --> C[FastAPI Backend]
    C --> D[(MySQL Application Database)]
    C --> E[Google Gemini API]
    C --> F[Machine Learning Models]
    D --> G[Python ETL]
    G --> H[(Analytics Database)]
    H --> I[Streamlit Analytics Dashboard]
```

This diagram represents a proposed deployment arrangement, not a claim that the application is currently hosted in production.

## 12. Backup and Maintenance

Recommended maintenance activities include:

- Regular MySQL database backups.
- Monitoring backend application logs.
- Updating Python and npm dependencies.
- Reviewing authentication and access permissions.
- Monitoring uploaded attachment storage.
- Checking Gemini API quota usage.
- Retraining machine learning models when sufficient new data becomes available.

## 13. Current Deployment Status

CivicTrack has been developed and run in a local development environment.

The frontend, backend, MySQL database, analytics dashboard, machine learning components, and AI assistant have been developed as part of the project.

A public production deployment is a separate future activity and requires hosting, production configuration, security review, and deployment validation.

## 14. Summary

CivicTrack provides a local development setup for a full-stack complaint management and analytics platform. The deployment approach described here provides a foundation for moving the application to a secure production environment.