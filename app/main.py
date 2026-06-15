from fastapi import FastAPI

from app.routes.states import router as states_router
from app.routes.hospitals import router as hospitals_router
from app.routes.forecast import router as forecast_router
from app.routes.summary import (
    router as summary_router
)

app = FastAPI(
    title="Healthcare Capacity Intelligence API",
    description="Healthcare Analytics and Forecasting Platform",
    version="1.0.0"
)

app.include_router(states_router)
app.include_router(hospitals_router)
app.include_router(forecast_router)
app.include_router(
    summary_router
)

@app.get("/")
def home():

    return {
        "message":
        "Healthcare Capacity Intelligence API"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }