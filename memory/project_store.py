"""
memory/project_store.py

Purpose
-------
Persist project-level memory.

Stores:
- dataset metadata
- project summaries
- user goals
"""

from __future__ import annotations

import json
import os


PROJECT_STORE = (
    "memory/project_memory.json"
)


def initialize():

    if not os.path.exists(
        PROJECT_STORE
    ):

        with open(
            PROJECT_STORE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                {},
                file,
                indent=4
            )


def load_project():

    initialize()

    with open(
        PROJECT_STORE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def save_project(
    data: dict
):

    initialize()

    with open(
        PROJECT_STORE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4
        )


def update_project(
    key,
    value
):

    project = load_project()

    project[key] = value

    save_project(project)