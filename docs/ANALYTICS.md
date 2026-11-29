# CivicTrack – Data Analytics Documentation

## 1. Overview

CivicTrack includes a Python-based analytics module that transforms operational complaint data into useful business insights.

The analytics component helps administrators understand complaint patterns, department performance, staff workload, resolution efficiency, and SLA performance.

The project uses Python, Pandas, NumPy, Matplotlib, Plotly, SQLAlchemy, and Streamlit.

## 2. Analytics Objectives

The main objectives are:

- Understand complaint submission patterns.
- Identify frequently reported complaint categories.
- Compare complaint volumes across departments.
- Monitor complaint resolution performance.
- Analyze staff workload.
- Evaluate SLA compliance.
- Identify data quality issues.
- Support data-driven public service decisions.

## 3. Data Sources

The analytics workflow uses data from the CivicTrack MySQL application database.

The following datasets are included in the analytics process:

| Dataset | Purpose |
|---|---|
| Complaint Details | Analyze complaint records and attributes |
| Resolution Metrics | Analyze complaint resolution duration |
| Department Summary | Compare complaint volumes across departments |
| Monthly Trends | Understand complaint patterns over time |
| Staff Workload | Analyze complaints assigned to staff |
| Feedback Ratings | Understand citizen feedback |
| Status History | Analyze complaint status changes |

## 4. Data Analysis Tools

| Tool / Library | Purpose |
|---|---|
| Python | Analytics programming |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Plotly | Interactive charts |
| SQLAlchemy | Database connectivity |
| Streamlit | Interactive analytics dashboard |

## 5. Exploratory Data Analysis (EDA)

Exploratory Data Analysis is used to understand the structure, quality, and patterns of the complaint data.

The analysis includes:

- Dataset dimensions and column information.
- Data types and missing values.
- Duplicate record detection.
- Complaint status distribution.
- Priority distribution.
- Department-wise complaint analysis.
- Complaint category analysis.
- Monthly complaint trends.
- Resolution-time distribution.
- Staff workload analysis.
- Feedback rating analysis.

Visualizations help identify patterns, unusual values, and areas requiring operational attention.

## 6. Key Performance Indicators (KPIs)

The analytics dashboard includes the following KPIs:

| KPI | Description |
|---|---|
| Total Complaints | Total number of recorded complaints |
| Resolved Complaints | Number of complaints marked resolved or closed |
| Active Complaints | Number of complaints still being processed |
| Cancelled Complaints | Number of cancelled complaints |
| Resolution Rate | Percentage of complaints resolved or closed |
| Average Resolution Time | Average time taken to resolve complaints |
| Median Resolution Time | Middle value of complaint resolution duration |
| SLA Compliance | Percentage of completed eligible complaints resolved within the SLA target |

The KPI values are calculated from the available dataset and may change as new complaint records are added.

## 7. Historical Dataset Observations

During an earlier analysis of the project dataset, the following observations were recorded:

| Metric | Historical Result |
|---|---:|
| Total Complaints | 37 |
| Resolved / Closed | 19 |
| Active | 11 |
| Cancelled | 7 |
| Resolution Rate | 51.35% |
| Average Resolution Time | Approximately 991.74 hours |
| Median Resolution Time | 77 hours |
| High Priority Complaints | 16 |
| Medium Priority Complaints | 14 |
| Critical Priority Complaints | 4 |
| Low Priority Complaints | 3 |

**Important:** These figures describe a historical development dataset, not live production performance. They should be recalculated when the underlying data changes.

## 8. Resolution Time Analysis

Resolution time analysis measures the time between complaint submission and resolution.

The project examines:

- Average resolution time.
- Median resolution time.
- Resolution-time distribution.
- Unusually long resolution durations.
- Differences between average and median values.

Outlier detection uses the Interquartile Range (IQR) method.

In the historical dataset, some unusually long resolution durations increased the average resolution time. Therefore, the median is also useful when interpreting typical resolution performance.

## 9. SLA Monitoring

Service Level Agreement (SLA) monitoring helps evaluate whether eligible complaints are resolved within their expected time limits.

The dashboard supports monitoring of:

- Complaints completed within SLA.
- Complaints completed after SLA.
- Active overdue complaints.
- Overall SLA compliance.

An earlier analysis recorded 29 eligible complaints, 18 completed complaints, and 15 completed within SLA.

These are historical figures and should not be treated as current operational results.

## 10. Streamlit Dashboard

The Streamlit dashboard provides an interactive interface for exploring analytics results.

Its analysis areas include:

- Overall complaint KPIs.
- Complaint status and priority.
- Department performance.
- Complaint category analysis.
- Monthly complaint trends.
- Resolution-time analysis.
- SLA monitoring.
- Staff workload.

Interactive charts help users explore operational patterns without requiring direct database queries.

## 11. Business Insights and Recommendations

Analytics can help administrators identify areas for improvement.

Examples include:

1. **Complaint resolution:** Monitor long-running complaints and investigate reasons for delays.
2. **Department performance:** Compare complaint volumes and resolution patterns across departments.
3. **Staff workload:** Identify uneven assignment distribution and support better workload planning.
4. **SLA monitoring:** Review overdue complaints and identify recurring causes of SLA breaches.
5. **Data quality:** Improve the completeness of complaint status and resolution timestamps.
6. **Citizen satisfaction:** Use feedback ratings to identify areas where service quality can improve.

These are analytical recommendations; they should be evaluated against updated operational data before decisions are made.

## 12. Summary

The CivicTrack analytics module converts complaint-management data into KPIs, visualizations, and operational insights. It supports monitoring through Python-based analysis and an interactive Streamlit dashboard.