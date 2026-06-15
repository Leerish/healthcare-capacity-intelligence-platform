from fastapi import APIRouter
import pandas as pd

router = APIRouter(
    prefix="/hospitals",
    tags=["Hospitals"]
)

hospital_df = pd.read_csv(
    "data/final/hospital_summary.csv"
)


@router.get("/top-stress")
def top_stress():

    top = (
        hospital_df
        .sort_values(
            "stress_score",
            ascending=False
        )
        .head(20)
    )

    return top.to_dict(
        orient="records"
    )