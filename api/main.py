from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes.analyze import router as analyze_router
from api.routes.visualize import router as visualize_router
from api.routes.insights import router as insights_router

app = FastAPI(
    title="DataSentinel AI API",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    analyze_router,
    prefix="/api"
)

app.include_router(
    visualize_router,
    prefix="/api"
)

app.include_router(
    insights_router,
    prefix="/api"
)


@app.get("/")
def root():
    return {
        "message": "DataSentinel AI API",
        "status": "running"
    }