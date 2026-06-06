"""
visualization/chart_builder.py

DataSentinel AI
Chart Builder

Purpose
-------
Build chart configurations
and actual visualizations.

Used By
-------
Visualization Studio
Visualization API
Plot Factory
"""

from __future__ import annotations

import pandas as pd

from visualization.plot_factory import (
    create_plot
)


class ChartBuilder:

    def __init__(
        self,
        df: pd.DataFrame
    ):
        self.df = df

    # ----------------------------------
    # Automatic Build
    # ----------------------------------

    def build_from_recommendation(
        self,
        recommendation: dict
    ):

        return create_plot(
            self.df,
            recommendation
        )

    # ----------------------------------
    # Manual Charts
    # ----------------------------------

    def line(
        self,
        x: str,
        y: str,
        title: str = "Line Chart"
    ):

        recommendation = {
            "chart_type": "line",
            "x": x,
            "y": y,
            "title": title
        }

        return create_plot(
            self.df,
            recommendation
        )

    def bar(
        self,
        x: str,
        y: str,
        title: str = "Bar Chart"
    ):

        recommendation = {
            "chart_type": "bar",
            "x": x,
            "y": y,
            "title": title
        }

        return create_plot(
            self.df,
            recommendation
        )

    def histogram(
        self,
        column: str,
        title: str = "Histogram"
    ):

        recommendation = {
            "chart_type": "histogram",
            "column": column,
            "title": title
        }

        return create_plot(
            self.df,
            recommendation
        )

    def scatter(
        self,
        x: str,
        y: str,
        title: str = "Scatter Plot"
    ):

        recommendation = {
            "chart_type": "scatter",
            "x": x,
            "y": y,
            "title": title
        }

        return create_plot(
            self.df,
            recommendation
        )

    def missingness(self):

        recommendation = {
            "chart_type": "missingness"
        }

        return create_plot(
            self.df,
            recommendation
        )