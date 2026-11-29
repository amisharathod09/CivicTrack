
from pathlib import Path

import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    f1_score,
    confusion_matrix,
    classification_report,
)
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import Pipeline


PROJECT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_DIR
    / "analytics"
    / "outputs"
    / "ml"
    / "priority_classification_dataset.csv"
)


def create_model(use_category_features):

    transformers = [
        ("title", TfidfVectorizer(max_features=100), "title"),
        (
            "description",
            TfidfVectorizer(max_features=200),
            "description",
        ),
        (
            "numerical",
            SimpleImputer(strategy="median"),
            ["submission_day", "submission_hour"],
        ),
    ]

    if use_category_features:
        transformers.append(
            (
                "categorical",
                __import__("sklearn").preprocessing.OneHotEncoder(
                    handle_unknown="ignore"
                ),
                ["category_name", "department_name", "area"],
            )
        )

    preprocessor = ColumnTransformer(transformers=transformers)

    return Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "classifier",
                LogisticRegression(
                    class_weight="balanced",
                    max_iter=2000,
                    random_state=42,
                ),
            ),
        ]
    )


def main():

    dataframe = pd.read_csv(DATA_PATH)

    cross_validation = StratifiedKFold(
        n_splits=3,
        shuffle=True,
        random_state=42,
    )

    y = dataframe["priority"]

    experiments = {
        "Model A - All Features": [
            "title",
            "description",
            "category_name",
            "department_name",
            "area",
            "submission_day",
            "submission_hour",
        ],
        "Model B - Text and Time Only": [
            "title",
            "description",
            "submission_day",
            "submission_hour",
        ],
    }

    print("\nPRIORITY MODEL COMPARISON")
    print("=" * 55)

    for name, features in experiments.items():

        use_category_features = "category_name" in features

        model = create_model(use_category_features)

        predictions = cross_val_predict(
            model,
            dataframe[features],
            y,
            cv=cross_validation,
        )

        print(f"\n{name}")
        print("-" * 55)

        print(
            "Accuracy:",
            round(accuracy_score(y, predictions), 4),
        )

        print(
            "Balanced Accuracy:",
            round(balanced_accuracy_score(y, predictions), 4),
        )

        print(
            "Macro F1:",
            round(
                f1_score(y, predictions, average="macro", zero_division=0),
                4,
            ),
        )
        priority_labels = ["Critical", "High", "Low", "Medium"]

        print("\nConfusion Matrix:")
        print(
            confusion_matrix(
                y,
                predictions,
                labels=priority_labels,
            )
        )

        print("\nClassification Report:")
        print(
            classification_report(
                y,
                predictions,
                labels=priority_labels,
                zero_division=0,
            )
        )
    print("\nComparison completed.")
    print("Both experiments used the same cross-validation splits.")
    print("No existing model or dataset was modified.")

    print(
        f"\nWARNING: Only {len(dataframe)} historical complaints are available. "
        "Results are experimental and should not guide real operations."
    )


if __name__ == "__main__":
    main()
