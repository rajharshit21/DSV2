from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import HTTPException

import pandas as pd

from visualization.chart_recommender import (
    recommend_charts
)

router = APIRouter(
    tags=["Visualization"]
)


@router.post("/visualize")
async def visualize_dataset(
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
                detail="Unsupported file type."
            )

        charts = recommend_charts(
            df,
            "general",
            "visualization"
        )

        return {
            "charts": charts
        }

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail=str(exc)
        )