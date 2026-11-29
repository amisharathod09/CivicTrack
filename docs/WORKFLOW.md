# CivicTrack – Complaint Management Workflow

## 1. Overview

CivicTrack follows a structured workflow to manage public service complaints, from citizen submission to resolution and feedback. Citizens, staff members, and administrators interact with the system according to their assigned roles.

## 2. Complaint Lifecycle

### Step 1: Citizen Registration and Login
- New citizens can create an account.
- Registered citizens can log in securely.
- The system provides role-based access for citizens, staff, and administrators.

### Step 2: Complaint Submission
- Citizens submit complaints through the application.
- They provide relevant complaint details, including category, department, and location.
- Citizens can optionally upload a complaint photo.
- Supported photo formats are JPG, JPEG, and PNG.
- The maximum attachment size is 5 MB.
- Submitted complaints are stored in the MySQL database with an initial status of `Submitted`.

### Step 3: Complaint Assignment
- Administrators review submitted complaints.
- Administrators assign complaints to appropriate staff members.
- Assignment information is stored so that the system can maintain assignment history.

### Step 4: Staff Complaint Management
- Staff members access complaints assigned to them.
- They review complaint details and update complaint statuses.
- Staff members can upload resolution evidence when handling complaints.
- Status changes are recorded in the complaint status history.

### Step 5: Citizen Complaint Tracking
- Citizens can view their submitted complaints.
- They can check the current status of each complaint.
- They can review the complaint's status history.
- Citizens can cancel complaints when the system permits cancellation.

### Step 6: Complaint Resolution and Feedback
- Staff members update complaints as they progress towards resolution.
- Resolution evidence can be attached to the complaint.
- Once a complaint is resolved or closed, citizens can provide feedback where applicable.
- Feedback ratings are stored for further analysis.

## 3. Analytics Workflow

CivicTrack also processes operational data to support administrative decision-making.

1. Complaint, assignment, status history, and feedback records are stored in the application database.
2. Python ETL scripts extract relevant data from the source database.
3. Data is cleaned and transformed for analytical use.
4. Processed data is loaded into the separate `civictrack_analytics` database.
5. Python analytics processes generate metrics and summaries.
6. A Streamlit dashboard presents complaint trends, department performance, staff workload, resolution metrics, and SLA monitoring.

## 4. Machine Learning Integration

Machine learning capabilities support complaint management.

- The priority prediction model helps estimate complaint priority using available complaint information.
- An SLA prediction model has been developed using historical complaint data.
- Predictions are intended to support operational decisions and should be interpreted carefully because the available historical dataset is limited.

## 5. AI Assistant Workflow

The CivicTrack AI Assistant provides an additional way for citizens to get information.

1. A citizen submits a question through the AI Assistant.
2. The backend checks the local FAQ knowledge base.
3. Relevant information is retrieved using TF-IDF and cosine similarity.
4. When appropriate, the retrieved information is used with the Google Gemini model to generate a response.
5. If the Gemini service is unavailable, local FAQ responses and fallback handling help the assistant respond.

The AI Assistant is a support feature. It does not replace the official complaint submission, assignment, or resolution workflow.

## 6. High-Level Workflow Diagram

```mermaid
flowchart TD
    A[Citizen Registration / Login] --> B[Submit Complaint]
    B --> C[Backend Validation]
    C --> D[(MySQL Application Database)]
    D --> E[Admin Reviews Complaint]
    E --> F[Admin Assigns Staff]
    F --> G[Staff Reviews Complaint]
    G --> H[Staff Updates Status]
    H --> I[Complaint Resolution]
    I --> J[Citizen Views Status and History]
    J --> K[Citizen Provides Feedback]

    D --> L[Python ETL]
    L --> M[(Analytics Database)]
    M --> N[Python Analytics]
    N --> O[Streamlit Dashboard]

    P[Citizen Question] --> Q[AI Assistant]
    Q --> R[FAQ Retrieval]
    R --> S[Gemini Response / Local Fallback]
```

## 7. Summary

CivicTrack connects complaint submission, administrative assignment, staff operations, citizen tracking, and feedback in one application. Its analytics, ETL, machine learning, and AI assistant capabilities extend the platform beyond basic complaint management and support data-driven public service operations.