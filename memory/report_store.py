"""
memory/report_store.py

Purpose
-------
Store generated reports.

Supported:
- Executive Summary
- Business Insights
- AI Insights
- Trust Reports
"""

from __future__ import annotations

import json
import os

from datetime import datetime


REPORT_DIRECTORY = (
    "reports/json"
)


def initialize():

    os.makedirs(
        REPORT_DIRECTORY,
        exist_ok=True
    )


def save_report(
    report_name: str,
    report_data: dict
):

    initialize()

    timestamp = (
        datetime.now()
        .strftime("%Y%m%d_%H%M%S")
    )

    filename = (
        f"{report_name}_{timestamp}.json"
    )

    filepath = os.path.join(
        REPORT_DIRECTORY,
        filename
    )

    with open(
        filepath,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            report_data,
            file,
            indent=4
        )

    return filepath


def load_report(
    filepath: str
):

    with open(
        filepath,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def list_reports():

    initialize()

    reports = []

    for file in os.listdir(
        REPORT_DIRECTORY
    ):

        if file.endswith(".json"):

            reports.append(file)

    return sorted(reports)