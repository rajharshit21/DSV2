"""
visualization/plot_factory.py

DataSentinel AI
Plot Factory

Purpose
-------
Generate Plotly figures from
chart recommendation objects.

Returns
-------
plotly.graph_objects.Figure
"""

from __future__ import annotations

import pandas as pd
import plotly.express as px


def build_line_chart(
    df,
    x,
    y,
    title
):

    return px.line(
        df,
        x=x,
        y=y,
        title=title
    )


def build_bar_chart(
    df,
    x,
    y,
    title
):

    return px.bar(
        df,
        x=x,
        y=y,
        title=title
    )


def build_histogram(
    df,
    column,
    title
):

    return px.histogram(
        df,
        x=column,
        title=title
    )


def build_scatter(
    df,
    x,
    y,
    title
):

    return px.scatter(
        df,
        x=x,
        y=y,
        title=title
    )


def build_missingness_chart(
    df
):

    missing = (
        df.isnull()
        .sum()
        .reset_index()
    )

    missing.columns = [
        "Column",
        "Missing"
    ]

    return px.bar(
        missing,
        x="Column",
        y="Missing",
        title="Missing Values by Column"
    )


def create_plot(
    df: pd.DataFrame,
    recommendation: dict
):

    chart_type = recommendation.get(
        "chart_type"
    )

    if chart_type == "line":

        return build_line_chart(
            df,
            recommendation["x"],
            recommendation["y"],
            recommendation["title"]
        )

    if chart_type == "bar":

        return build_bar_chart(
            df,
            recommendation["x"],
            recommendation["y"],
            recommendation["title"]
        )

    if chart_type == "histogram":

        return build_histogram(
            df,
            recommendation["column"],
            recommendation["title"]
        )

    if chart_type == "scatter":

        return build_scatter(
            df,
            recommendation["x"],
            recommendation["y"],
            recommendation["title"]
        )

    if chart_type == "missingness":

        return build_missingness_chart(
            df
        )

    return None