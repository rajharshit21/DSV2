from typing import Dict, Any
import matplotlib.pyplot as plt
import pandas as pd
import os

PLOT_DIR = "reports/plots"
os.makedirs(PLOT_DIR, exist_ok=True)


class VisualizationError(Exception):
    """Raised when visualization fails."""
    pass


def plot_missingness(df):
    missing_pct = df.isna().mean() * 100

    plt.figure(figsize=(10, 6))
    missing_pct.sort_values().plot(kind="bar")
    plt.title("Missing Value Percentage per Column")
    plt.ylabel("Percentage")
    plt.tight_layout()

    path = os.path.join(PLOT_DIR, "missingness.png")
    plt.savefig(path, dpi=300)
    plt.show()



def plot_column_risk(quality_report):
    risk = {
        col: info["risk_score"]
        for col, info in quality_report["columns"].items()
    }

    plt.figure(figsize=(8, 6))
    pd.Series(risk).sort_values().plot(kind="barh")
    plt.title("Column Risk Scores")
    plt.tight_layout()

    path = os.path.join(PLOT_DIR, "column_risk.png")
    plt.savefig(path, dpi=300)
    plt.show()



def plot_trust_scores(trust_report):
    scores = trust_report["column_trust_scores"]

    plt.figure(figsize=(8, 6))
    pd.Series(scores).sort_values().plot(kind="barh")
    plt.title("Column Trust Scores")
    plt.tight_layout()

    path = os.path.join(PLOT_DIR, "trust_scores.png")
    plt.savefig(path, dpi=300)
    plt.show()



def plot_dataset_summary(quality_report, trust_report):
    labels = ["Average Risk", "Readiness Score"]
    values = [
        quality_report["dataset_summary"]["average_risk"],
        trust_report["dataset_readiness"]["readiness_score"] / 100
    ]

    plt.figure(figsize=(6, 4))
    plt.bar(labels, values)
    plt.title("Dataset Quality Summary")
    plt.tight_layout()

    path = os.path.join(PLOT_DIR, "dataset_summary.png")
    plt.savefig(path, dpi=300)
    plt.show()
