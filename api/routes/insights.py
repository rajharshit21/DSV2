from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import HTTPException

import pandas as pd

from pipeline.runner import run_pipeline_from_df

from intelligence.insight_engine import (
    generate_insights
)

from llm.dataset_summary import (
    generate_dataset_summary
)

from intelligence.dataset_classifier import (
    classify_dataset
)

router = APIRouter(
    tags=["Insights"]
)


@router.post("/insights")
async def generate_dataset_insights(
    file: UploadFile = File(...)
):

    try:

        filename = file.filename.lower()

        if filename.endswith(".csv"):

            df = pd.read_csv(file.file)

        elif filename.endswith(".xlsx"):

            df = pd.read_excel(file.file)

        else:

            raise HTTPException(
                status_code=400,
                detail="Unsupported file."
            )

        result = run_pipeline_from_df(df)

        dataset_info = classify_dataset(df)

        readiness = result.get(
            "dataset_readiness",
            {}
        )

        trust_report = {
            "dataset_readiness":
            readiness
        }

        insights = generate_insights(
            result,
            trust_report
        )

        try:

            summary = generate_dataset_summary(
                dataset_info["dataset_type"],
                insights,
                trust_report
            )

        except Exception:

            summary = (
                "AI summary unavailable."
            )

        return {
            "dataset_type": dataset_info,
            "insights": insights,
            "summary": summary
        }

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail=str(exc)
        )