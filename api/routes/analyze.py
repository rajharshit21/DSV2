from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import HTTPException

import pandas as pd

from pipeline.runner import run_pipeline_from_df
from intelligence.dataset_classifier import classify_dataset

router = APIRouter(
    tags=["Analysis"]
)


@router.post("/analyze")
async def analyze_dataset(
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
                detail="Only CSV and XLSX supported."
            )

        dataset_info = classify_dataset(df)

        result = run_pipeline_from_df(df)

        return {
            "dataset_type": dataset_info,
            "analysis": result
        }

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail=str(exc)
        )