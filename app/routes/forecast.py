from fastapi import APIRouter
import pandas as pd


from app.services.forecast_service import (
    predict_next_week,
    predict_next_12_weeks
)



router = APIRouter(
    prefix="/forecast",
    tags=["Forecast"]
)

forecast_df = pd.read_csv(
    "data/final/forecast_results.csv"
)


@router.get("/")
def forecast():

    return forecast_df.to_dict(
        orient="records"
    )
    
    
router = APIRouter(
    prefix="/forecast",
    tags=["Forecast"]
)


@router.get("/next-week")
def next_week():

    return predict_next_week()

@router.get("/next-12-weeks")
def next_12_weeks():

    return predict_next_12_weeks()

