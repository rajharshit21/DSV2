WORKFLOWS = {

    "business_insights": [
        "profiling",
        "insights",
        "summary"
    ],

    "quality_analysis": [
        "profiling",
        "missingness",
        "trust_score"
    ],

    "visualization": [
        "chart_recommender"
    ]
}


def route_analysis(
    dataset_type,
    user_goal
):

    return WORKFLOWS.get(
        user_goal,
        ["profiling"]
    )