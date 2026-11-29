# CivicTrack – Database Documentation

## 1. Overview

CivicTrack uses MySQL to store application data and manage public service complaints.

The project uses two databases:

- `civictrack_db` – stores operational application data.
- `civictrack_analytics` – stores processed data used for analytics and reporting.

The backend connects to MySQL through SQLAlchemy.

## 2. Application Database

The primary database is `civictrack_db`.

It supports user authentication, complaint management, staff assignment, complaint status tracking, attachments, and citizen feedback.

### Main Database Modules

| Module / Table Area | Purpose |
|---|---|
| Users | Stores citizen, staff, and administrator account information |
| Departments | Stores public service department information |
| Categories | Stores complaint categories |
| Locations | Stores complaint location information |
| Service Requests | Stores complaint details submitted by citizens |
| Assignments | Records staff assignment information |
| Status History | Maintains complaint status change history |
| Feedback | Stores citizen feedback and ratings |
| Attachments | Stores metadata for uploaded complaint and resolution files |

*Note: These are the main application data areas. Refer to the actual SQLAlchemy models and database schema for exact table names and column definitions.*

## 3. Main Data Relationships

The application uses relationships between users, departments, complaints, assignments, status history, feedback, and attachments.

Conceptually:

- A citizen can submit multiple service requests.
- A service request belongs to a relevant category and location.
- A department handles complaints related to its services.
- A service request can have assignment records for staff members.
- A service request can have multiple status history records.
- A service request can have feedback when feedback is submitted.
- A service request can have associated attachments.

## 4. Conceptual Entity Relationship Diagram

```mermaid
erDiagram
    USERS ||--o{ SERVICE_REQUESTS : submits
    DEPARTMENTS ||--o{ SERVICE_REQUESTS : handles
    CATEGORIES ||--o{ SERVICE_REQUESTS : classifies
    LOCATIONS ||--o{ SERVICE_REQUESTS : identifies
    SERVICE_REQUESTS ||--o{ ASSIGNMENTS : has
    USERS ||--o{ ASSIGNMENTS : receives
    SERVICE_REQUESTS ||--o{ STATUS_HISTORY : tracks
    SERVICE_REQUESTS ||--o{ FEEDBACK : receives
    SERVICE_REQUESTS ||--o{ ATTACHMENTS : contains
```

This diagram illustrates the conceptual relationships. It is not a replacement for the exact database schema or foreign-key definitions.

## 5. Analytics Database

The separate database `civictrack_analytics` stores processed data for reporting and analysis.

The analytics workflow uses Python ETL scripts to extract data from the application database, transform it, and load analytical tables.

The analytics layer includes datasets and tables for:

- Complaint details
- Complaint resolution metrics
- Department complaint summaries
- Monthly complaint trends
- Staff workload
- Feedback ratings
- Complaint status history

These datasets support the Streamlit analytics dashboard and machine learning workflows.

## 6. Database Access and Configuration

Database connection settings are managed through environment variables.

The backend reads its configuration from the `.env` file. The file must not be committed to GitHub because it may contain database credentials and other secrets.

A `.env.example` file can be used to document the required configuration variables without exposing real credentials.

## 7. Data Handling and Security

CivicTrack follows these basic data-handling practices:

- Database access is performed through the backend.
- Authentication and role-based authorization restrict access to application features.
- Citizens should only access their own complaint information.
- Uploaded files are subject to supported-format and size validation.
- Database credentials and API keys must remain outside source control.
- Analytical data is stored separately from the operational application database.

## 8. Summary

The two-database design separates day-to-day complaint management from analytical processing.

The application database supports operational workflows, while the analytics database supports reporting, business insights, and machine learning.