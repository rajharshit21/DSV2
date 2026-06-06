def generate_insights(
    quality_report,
    trust_report=None,
):

    insights = []
    if trust_report is None:
        trust_report = quality_report.get(
            "trust_report",
            {}
        )
        missingness_report = quality_report.get(
            "missingness_report",
            {}
        )
        quality_report = quality_report.get(
            "quality_report",
            quality_report
        )
    else:
        missingness_report = {}


    
    readiness = trust_report.get(
        "dataset_readiness",
        {}
    )

    score = readiness.get(
        "readiness_score",
        readiness.get(
            "score",
            0
        )
    )

    if score < 60:
        insights.append(
            "Dataset readiness is below production threshold."
        )

    for column, info in quality_report.get(
        "columns",
        {}
    ).items():

        
        if info.get("risk_score", 0) >= 0.5:
            insights.append(
                f"{column} has elevated quality risk ({info.get('label', 'unknown')})."
            )

        missing_info = missingness_report.get(
            column,
            {}
        )
        missing = missing_info.get(
            "missing_rate",
            0
        ) * 100

        if missing > 20:
            insights.append(
                f"{column} contains {missing:.1f}% missing values."
            )

        insights.append(
            "No major data quality risks were detected."
        )

    return insights