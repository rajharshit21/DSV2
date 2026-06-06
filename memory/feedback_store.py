"""
memory/feedback_store.py

Purpose
-------
Capture user feedback
for future model improvement.

Future:
--------
Can become RLHF-like
feedback pipeline.
"""

from __future__ import annotations

import json
import os

from datetime import datetime


FEEDBACK_FILE = (
    "memory/user_feedback.json"
)


def initialize():

    if not os.path.exists(
        FEEDBACK_FILE
    ):

        with open(
            FEEDBACK_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                [],
                file,
                indent=4
            )


def load_feedback():

    initialize()

    with open(
        FEEDBACK_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def save_feedback(
    feedback_list
):

    with open(
        FEEDBACK_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            feedback_list,
            file,
            indent=4
        )


def add_feedback(
    category: str,
    rating: int,
    comment: str
):

    feedback = load_feedback()

    feedback.append(
        {
            "timestamp":
            datetime.now().isoformat(),

            "category":
            category,

            "rating":
            rating,

            "comment":
            comment
        }
    )

    save_feedback(
        feedback
    )


def get_average_rating():

    feedback = load_feedback()

    if not feedback:
        return 0

    ratings = [
        item["rating"]
        for item in feedback
    ]

    return round(
        sum(ratings) / len(ratings),
        2
    )


def feedback_statistics():

    feedback = load_feedback()

    return {
        "total_feedback":
        len(feedback),

        "average_rating":
        get_average_rating()
    }


if __name__ == "__main__":

    add_feedback(
        category="AI Insights",
        rating=5,
        comment="Very useful"
    )

    print(
        feedback_statistics()
    )