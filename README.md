# CivicTrack – AI-Powered Smart Public Service Request & Operations Analytics Platform

CivicTrack is a full-stack public service request management platform designed to help citizens submit and track complaints while enabling government staff and administrators to manage requests efficiently.

The platform combines web application development, data analytics, ETL, machine learning, and Generative AI to improve public service operations and support data-driven decision-making.

## Project Objectives

- Provide citizens with an easy way to register and track public service complaints.
- Help staff manage assigned complaints and update their progress.
- Enable administrators to monitor complaints, staff, and department performance.
- Analyze complaint trends and resolution performance.
- Use machine learning to support complaint priority prediction.
- Provide an AI-powered assistant to answer citizen questions.

## Technology Stack

### Frontend
- React
- Vite
- JavaScript
- React Router
- Axios
- Recharts
- Lucide React

### Backend
- Python
- FastAPI
- SQLAlchemy
- PyMySQL
- JWT Authentication
- Argon2 Password Hashing
- Python-dotenv
- Google GenAI SDK

### Database
- MySQL

### Data Analytics and Visualization
- Python
- Pandas
- NumPy
- Plotly
- Streamlit
- SQL

### Machine Learning
- Scikit-learn
- TF-IDF and text-based features
- Classification models
- Joblib

### Generative AI
- Google Gemini API
- Retrieval-Augmented Generation (RAG)
- TF-IDF-based knowledge retrieval
- CivicTrack FAQ knowledge base

## Main Features

### 1. Citizen Module
- Citizen registration and login.
- Submit public service complaints.
- Select complaint departments and categories.
- Upload complaint photographs.
- View submitted complaints.
- Track complaint status and history.
- Cancel eligible complaints.
- Submit feedback and ratings.

### 2. Staff Module
- Staff login.
- View assigned complaints.
- Manage complaint progress.
- Update complaint status.
- Upload resolution evidence.
- View assignment and status history.

### 3. Admin Module
- Administrative dashboard.
- Monitor complaint statistics.
- Manage staff accounts.
- Assign complaints to staff.
- View department-level performance.
- Monitor complaint status and operational metrics.

### 4. Complaint Attachment Management
- Upload complaint photographs.
- Upload staff resolution evidence.
- Support JPG, JPEG, and PNG formats.
- Maximum attachment size: 5 MB.
- Download uploaded attachments.

## Data Analytics

The analytics component extracts complaint information from the CivicTrack MySQL database and prepares it for analysis.

### Analytics Activities
- Data extraction.
- Data cleaning and transformation.
- Exploratory Data Analysis (EDA).
- Complaint trend analysis.
- Department performance analysis.
- Staff workload analysis.
- Resolution time analysis.
- SLA monitoring.
- Data quality assessment.

### Key Analytical Metrics
- Total complaints.
- Resolved and active complaints.
- Complaint resolution rate.
- Average and median resolution time.
- Department-wise complaint distribution.
- Staff workload.
- SLA compliance.
- Complaint priority distribution.

### Interactive Dashboard

A Streamlit dashboard presents important operational metrics and visualizations to support analysis and decision-making.

## ETL Pipeline

The ETL pipeline is organized into three stages:

1. **Extract:** Retrieve source data from the CivicTrack database.
2. **Transform:** Clean and prepare data for analysis.
3. **Load:** Store transformed data in the analytics database.

The analytics pipeline uses a separate analytics database to support reporting without depending directly on the operational reporting tables.

## Machine Learning

CivicTrack includes a machine learning component for complaint priority prediction.

### Priority Classification
- Prepare complaint data for model training.
- Extract relevant features from complaint information.
- Train and compare classification models.
- Save the selected trained model.
- Integrate priority prediction into the backend application.

### SLA Breach Prediction
An experimental model was also developed to explore whether historical complaint information can help identify potential SLA breaches.

**Important:** The historical SLA dataset contains very few breach examples. Its evaluation results should not be interpreted as evidence of production-level predictive reliability.

## Generative AI – CivicTrack Assistant

CivicTrack includes an AI-powered citizen assistant that helps answer questions about the platform.

### Capabilities
- Answer questions about complaint submission.
- Explain complaint tracking.
- Provide information about departments and complaint categories.
- Explain staff and administrator functionality.
- Answer questions about complaint attachments.
- Retrieve relevant information from the CivicTrack FAQ knowledge base.

### RAG Architecture

The assistant uses Retrieval-Augmented Generation (RAG).

1. Receive a citizen question.
2. Search the local knowledge base using TF-IDF and cosine similarity.
3. Retrieve relevant information.
4. Use the retrieved information to generate a response through Google Gemini.
5. Provide a local knowledge-based fallback when the AI service is unavailable.

The assistant is designed to answer using CivicTrack information rather than inventing unsupported platform features.

## Project Architecture

```text
CivicTrack/
│
├── database/
│
├── backend/
│   └── app/
│       ├── models/
│       ├── schemas/
│       ├── routes/
│       ├── services/
│       ├── middleware/
│       ├── utils/
│       ├── config/
│       └── knowledge_base/
│
├── frontend/
│   └── src/
│       ├── assets/
│       ├── pages/
│       ├── services/
│       ├── components/
│       └── context/
│
├── analytics/
│   ├── outputs/
│   ├── etl/
│   └── ml/
│
├── dashboard/
│
└── analytics_venv/
```

## Installation and Setup

### Prerequisites

- Python
- Node.js and npm
- MySQL Server
- MySQL Workbench (recommended)
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/amisharathod09/CivicTrack.git
cd CivicTrack
```

### 2. Configure the MySQL Database

Create the required MySQL databases:

- `civictrack_db`
- `civictrack_analytics`

Configure the database connection details in the backend environment file.

### 3. Backend Setup

Open a terminal:

```powershell
cd backend
python -m venv venv314
.\venv314\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create a `.env` file inside the `backend` directory.

Configure the following variables:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=civictrack_db
DB_USER=your_database_user
DB_PASSWORD=your_database_password

JWT_SECRET_KEY=your_secure_secret
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

GEMINI_API_KEY=your_gemini_api_key
```

Use your actual database credentials and API key. Never commit your `.env` file to GitHub.

Start the backend:

```powershell
python -m uvicorn app.main:app --reload
```

Backend API:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### 4. Frontend Setup

Open another terminal:

```powershell
cd frontend
npm install
npm run dev
```

Frontend application:

http://localhost:5173

### 5. Analytics Environment

The analytics component uses a separate Python environment.

Activate the environment:

```powershell
.\analytics_venv\Scripts\Activate.ps1
```

Install the analytics dependencies required by the project, including Pandas, NumPy, Plotly, Streamlit, Scikit-learn, SQLAlchemy, and PyMySQL.

Run the analytics dashboard from the project root:

```powershell
python -m streamlit run dashboard/app.py
```

## Project Development Status

| Component | Status |
|---|---|
| React frontend | Completed |
| FastAPI backend | Completed |
| MySQL integration | Completed |
| Authentication and role management | Completed |
| Citizen, staff and admin workflows | Completed |
| Complaint attachment management | Completed |
| Python data analytics | Completed |
| Streamlit dashboard | Completed |
| ETL pipeline | Completed |
| ML priority prediction | Integrated |
| SLA breach prediction | Experimental |
| GenAI / RAG assistant | Implemented |
| Final documentation | In progress |
| Deployment | Planned |

## Future Improvements

- Deploy the frontend and backend to production hosting.
- Improve machine learning performance with more historical complaint data.
- Expand the AI assistant knowledge base.
- Add further operational analytics.
- Improve production monitoring and automated testing.

## Author

**Amisha Rathod**

Bachelor of Computer Science (BCS)

Project: CivicTrack – AI-Powered Smart Public Service Request & Operations Analytics Platform

GitHub: https://github.com/amisharathod09

---

Developed as a practical project combining full-stack development, data analytics, machine learning, and Generative AI.