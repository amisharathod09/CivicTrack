# CivicTrack – ETL Documentation

## 1. Overview

CivicTrack uses an Extract, Transform, Load (ETL) pipeline to prepare application data for analytics and reporting.

The ETL process transfers relevant data from the operational MySQL database, processes it using Python, and loads the results into a separate analytics database.

This separation helps keep operational complaint management independent from analytical processing.

## 2. ETL Objectives

The main objectives are:

- Extract relevant complaint-management data.
- Prepare data for analytical use.
- Handle missing and inconsistent values.
- Generate structured analytical datasets.
- Load processed data into the analytics database.
- Support the Streamlit dashboard and machine learning workflows.

## 3. ETL Architecture

The pipeline follows three main stages:

```mermaid id="8d2j1f"
flowchart TD
    A[(civictrack_db)] --> B[Extract]
    B --> C[Transform]
    C --> D[Load]
    D --> E[(civictrack_analytics)]
    E --> F[Python Analytics]
    F --> G[Streamlit Dashboard]
    E --> H[Machine Learning Datasets]
```

## 4. Source and Target Databases

| Database | Role |
|---|---|
| `civictrack_db` | Operational source database |
| `civictrack_analytics` | Analytics target database |

The source database contains application records such as complaints, assignments, status history, and feedback.

The target database stores processed datasets for reporting and analysis.

## 5. ETL Project Structure

The ETL implementation is organized under:

```text id="n7d8y2"
analytics/
└── etl/
    ├── __init__.py
    ├── extract.py
    ├── transform.py
    └── load.py
```

### Extract – `extract.py`

The extraction stage connects to the source database and retrieves the data required for analytics.

It prepares datasets from the available application data and analytical views.

### Transform – `transform.py`

The transformation stage prepares extracted data for analysis.

Depending on the dataset, processing includes:

- Cleaning and standardizing data.
- Handling missing values.
- Converting data types.
- Preparing complaint resolution metrics.
- Generating department-level summaries.
- Preparing monthly trend data.
- Preparing staff workload information.
- Creating structured analytical outputs.

### Load – `load.py`

The loading stage writes processed datasets into `civictrack_analytics`.

The loaded tables provide structured data for dashboard reporting and further analysis.

## 6. Analytical Datasets

The ETL pipeline prepares datasets for the following analytical areas:

| Dataset | Analytical Purpose |
|---|---|
| Complaint Details | Complaint-level analysis |
| Resolution Metrics | Resolution duration analysis |
| Department Summary | Department performance |
| Monthly Trends | Time-based complaint analysis |
| Staff Workload | Staff assignment analysis |
| Feedback Ratings | Citizen feedback analysis |
| Status History | Complaint status tracking |

## 7. Running the ETL Pipeline

Run the commands from the project root directory:

```powershell
cd E:\CivicTrack
```

Activate the Python environment used for analytics:

```powershell
.\analytics_venv\Scripts\Activate.ps1
```

Run extraction:

```powershell
python -m analytics.etl.extract
```

Run transformation:

```powershell
python -m analytics.etl.transform
```

Run loading:

```powershell
python -m analytics.etl.load
```

The stages should be executed in order so that transformation uses extracted data and loading uses the transformed outputs.

## 8. Output and Integration

The ETL pipeline produces processed datasets and loads analytical tables into `civictrack_analytics`.

These outputs support:

- Python-based exploratory data analysis.
- Streamlit dashboard reporting.
- Complaint resolution analysis.
- SLA monitoring.
- Staff workload analysis.
- Machine learning dataset preparation.

## 9. Data Quality Considerations

Data quality is important for reliable analysis.

The ETL workflow considers:

- Missing values.
- Incorrect data types.
- Incomplete resolution timestamps.
- Duplicate or inconsistent records.
- Unusual resolution durations.
- Consistency between source and transformed datasets.

Historical records may contain incomplete information. Such limitations should be considered when interpreting analytical results.

## 10. Summary

The CivicTrack ETL pipeline connects operational complaint data with the analytics environment. Its modular Python implementation separates extraction, transformation, and loading, making analytical data preparation easier to maintain and extend.