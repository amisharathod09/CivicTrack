# CivicTrack – Machine Learning Documentation

## 1. Overview

CivicTrack includes machine learning capabilities to support complaint management and operational decision-making.

The ML component uses Python and Scikit-learn to develop predictive models using historical complaint data.

The project focuses on two areas:

- Complaint priority prediction.
- SLA breach prediction.

These models are intended to assist administrators and staff. Their predictions should support, not replace, human decisions.

## 2. Objectives

The machine learning module aims to:

- Explore historical complaint data.
- Prepare datasets for model training.
- Train and compare suitable classification models.
- Evaluate model performance.
- Integrate the selected prediction functionality with the backend.
- Support better complaint prioritization and SLA monitoring.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Model development |
| Pandas | Dataset preparation |
| NumPy | Numerical processing |
| Scikit-learn | Model training and evaluation |
| Joblib | Saving and loading trained models |
| SQLAlchemy | Database connectivity |

## 4. Machine Learning Project Structure

The machine learning implementation is organized under:

```text
analytics/
└── ml/
    ├── datasets and generated outputs
    ├── model training scripts
    ├── model comparison scripts
    └── saved model files
```

The exact files may evolve as additional models and experiments are added.

## 5. Complaint Priority Prediction

The priority prediction functionality estimates the priority of a complaint from available complaint information.

The predicted priority can help support complaint review and prioritization.

The model development process includes:

1. Preparing historical complaint data.
2. Selecting relevant input features.
3. Encoding and preparing the data.
4. Training classification models.
5. Comparing model performance.
6. Saving the selected model.
7. Loading the trained model through the backend integration.

The prediction should be reviewed against the actual complaint details before operational action is taken.

## 6. SLA Breach Prediction

SLA breach prediction aims to estimate whether an eligible complaint may exceed its expected resolution time.

The project prepares a dataset containing historical SLA-related information.

The target classes are:

- Within SLA
- Breached SLA

The model training workflow includes:

1. Preparing the SLA prediction dataset.
2. Selecting relevant features.
3. Preparing the target variable.
4. Training classification models.
5. Evaluating performance using cross-validation.
6. Saving the trained model.

### Historical Dataset Observation

An earlier SLA dataset contained:

| Class | Records |
|---|---:|
| Within SLA | 15 |
| Breached SLA | 3 |
| Total | 18 |

An earlier cross-validation experiment recorded a balanced accuracy score of 1.0.

**Important limitation:** Only three breached-SLA examples were available in that dataset. A high validation score from such a small and imbalanced dataset does not demonstrate reliable real-world predictive performance. More historical examples and independent testing are required.

## 7. Model Evaluation

Model evaluation is important for understanding how well a classifier performs.

The project uses Scikit-learn evaluation techniques, including:

- Cross-validation.
- Accuracy.
- Balanced accuracy.
- Classification performance comparison.

For imbalanced classification problems, balanced accuracy and class-level evaluation are particularly useful.

Future evaluation should also include a confusion matrix, precision, recall, F1-score, and a separate test dataset when sufficient records are available.

## 8. Model Storage and Backend Integration

Trained models are saved using Joblib.

The backend can load the saved model and use it for prediction through the relevant service functionality.

This separates model training from application prediction, allowing models to be retrained without rewriting the complete application.

## 9. Limitations and Future Improvements

The current historical dataset is relatively small, which limits the reliability and generalization of predictive models.

Future improvements include:

- Collecting more real complaint records.
- Improving feature selection.
- Handling class imbalance.
- Comparing additional classification algorithms.
- Performing independent model testing.
- Monitoring prediction quality over time.
- Retraining models when sufficient new data becomes available.
- Providing clear explanations of model predictions.

## 10. Summary

The CivicTrack machine learning module extends complaint management with priority and SLA prediction capabilities. It demonstrates how historical operational data can be used to build predictive models, while recognizing the need for larger datasets and further validation before relying on predictions in real-world decisions.