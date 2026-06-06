"""
ml/training_history.py

DataSentinel AI
Training History Tracking

Purpose
-------
- Record every training run
- Store metadata
- Track model performance
- Audit ML evolution

Storage
-------
reports/training_history.json
"""

from __future__ import annotations

import json
import os

from datetime import datetime
from typing import Dict
from typing import Any


HISTORY_FILE = (
    "reports/training_history.json"
)


def ensure_history_file() -> None:
    """
    Create history file if missing.
    """

    directory = os.path.dirname(
        HISTORY_FILE
    )

    os.makedirs(
        directory,
        exist_ok=True
    )

    if not os.path.exists(
        HISTORY_FILE
    ):

        with open(
            HISTORY_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                [],
                file,
                indent=4
            )


def load_history() -> list:
    """
    Load training history.
    """

    ensure_history_file()

    with open(
        HISTORY_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def save_history(
    history: list
) -> None:
    """
    Persist history.
    """

    ensure_history_file()

    with open(
        HISTORY_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            history,
            file,
            indent=4
        )


def record_training_run(
    model_name: str,
    sample_count: int,
    class_count: int,
    accuracy: float | None = None,
    metadata: Dict[str, Any] | None = None
) -> None:
    """
    Record training event.
    """

    history = load_history()

    entry = {
        "timestamp":
        datetime.now().isoformat(),

        "model_name":
        model_name,

        "sample_count":
        sample_count,

        "class_count":
        class_count,

        "accuracy":
        accuracy,

        "metadata":
        metadata or {}
    }

    history.append(
        entry
    )

    save_history(
        history
    )


def latest_training_run():
    """
    Get latest run.
    """

    history = load_history()

    if not history:
        return None

    return history[-1]


def get_training_statistics():
    """
    Aggregate history stats.
    """

    history = load_history()

    if not history:

        return {
            "total_runs": 0,
            "latest_model": None,
            "best_accuracy": None
        }

    accuracies = [
        item["accuracy"]
        for item in history
        if item["accuracy"] is not None
    ]

    return {
        "total_runs":
        len(history),

        "latest_model":
        history[-1]["model_name"],

        "best_accuracy":
        max(accuracies)
        if accuracies
        else None
    }


def clear_history():
    """
    Reset history.
    """

    save_history([])


# ------------------------------------------
# TEST
# ------------------------------------------

if __name__ == "__main__":

    record_training_run(
        model_name="quality_model",
        sample_count=150,
        class_count=4,
        accuracy=0.91
    )

    print(
        latest_training_run()
    )

    print(
        get_training_statistics()
    )