from fastapi import APIRouter
import pandas as pd

router = APIRouter(
    prefix="/states",
    tags=["States"]
)

state_df = pd.read_csv(
    "data/final/state_summary.csv"
)


@router.get("/")
def get_states():

    return state_df.to_dict(
        orient="records"
    )