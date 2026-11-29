# CivicTrack – Testing Documentation

## 1. Overview

Testing is an important part of CivicTrack development. It helps verify that application features work correctly, data is processed as expected, and errors are handled appropriately.

CivicTrack includes a React frontend, FastAPI backend, MySQL databases, Python analytics, ETL scripts, machine learning components, and a Generative AI assistant.

Testing is performed at different levels according to the functionality being developed.

## 2. Testing Objectives

The main testing objectives are:

- Verify application functionality.
- Validate API request and response handling.
- Check database operations.
- Test authentication and role-based access.
- Validate complaint submission and tracking.
- Check file upload and download functionality.
- Verify analytics and ETL processing.
- Evaluate machine learning model behavior.
- Test AI assistant responses and fallback handling.
- Identify and fix errors during development.

## 3. Testing Tools and Technologies

| Tool | Purpose |
|---|---|
| Pytest | Python automated testing |
| FastAPI Swagger UI | API exploration and manual endpoint testing |
| MySQL Workbench | Database inspection and query validation |
| Browser | Frontend functionality testing |
| Vite Build | Frontend production-build validation |
| Scikit-learn | Machine learning model evaluation |

## 4. Application Testing

The main application features include:

### Authentication
- Citizen registration and login.
- Role-based access for citizens, staff, and administrators.
- Protected API access.

### Complaint Management
- Complaint submission.
- Complaint status tracking.
- Complaint cancellation where permitted.
- Status history.

### Staff and Admin Operations
- Staff management.
- Complaint assignment.
- Staff complaint updates.
- Administrative dashboard functionality.

### Attachments
- Complaint photo uploads.
- Resolution evidence uploads.
- Supported image format validation.
- Maximum file size validation.
- Attachment downloads.

## 5. Backend API Testing

FastAPI provides interactive Swagger documentation at:

```text
http://127.0.0.1:8000/docs
```

Swagger UI is used to inspect registered endpoints and perform manual API tests.

API testing covers request validation, authentication, authorization, and response handling.

## 6. Frontend Build Validation

The React frontend is built using Vite.

The production build can be checked from the project root:

```powershell
cd E:\CivicTrack
npm run build
```

A successful build confirms that Vite can compile the frontend application. Build success alone does not guarantee that every browser interaction works correctly.

## 7. Python and Analytics Testing

Python analytics and ETL modules are validated by running their respective scripts and checking generated outputs.

Validation includes:

- Dataset dimensions.
- Column and data types.
- Missing values.
- Processed dataset availability.
- ETL output generation.
- Analytics database loading.

## 8. Machine Learning Evaluation

Machine learning models are evaluated using Scikit-learn techniques.

The project includes cross-validation and classification performance evaluation.

Because the historical SLA dataset contains very few breached-SLA examples, its validation results must be interpreted cautiously. Additional historical data and independent testing are needed before production use.

## 9. AI Assistant Testing

The AI assistant has been tested with questions about CivicTrack functionality.

Previously tested topics include:

- How citizens can track complaints.
- Staff resolution evidence.
- Administrator capabilities.
- Maximum attachment size.
- Questions outside the available knowledge base.

Testing also considers local FAQ responses and fallback behavior when the external Gemini service is unavailable.

## 10. Known Limitations

- The available complaint dataset is small.
- Some historical records contain missing resolution timestamps.
- SLA breach examples are limited.
- External Gemini API availability and quota can affect generated responses.
- A successful frontend build does not replace end-to-end browser testing.
- Test results may change as application code and datasets are updated.

## 11. Future Testing Improvements

Future improvements include:

- Expanding automated backend test coverage.
- Adding frontend component and integration tests.
- Adding end-to-end testing for citizen, staff, and admin workflows.
- Testing API authorization boundaries.
- Adding database integration tests.
- Increasing machine learning test coverage.
- Automating regression testing through CI/CD.

## 12. Summary

Testing and validation help maintain the reliability of CivicTrack across its frontend, backend, database, analytics, machine learning, and AI assistant components. Continued automated and end-to-end testing will strengthen the platform as it evolves.