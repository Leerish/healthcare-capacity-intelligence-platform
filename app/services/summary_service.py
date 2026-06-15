import pandas as pd


STATE_PATH = "data/final/state_summary.csv"
HOSPITAL_PATH = "data/final/hospital_summary.csv"


def get_summary():

    state_df = pd.read_csv(STATE_PATH)

    hospital_df = pd.read_csv(HOSPITAL_PATH)

    top_state = (
        state_df
        .sort_values(
            "stress_score",
            ascending=False
        )
        .iloc[0]
    )

    top_hospital = (
        hospital_df
        .sort_values(
            "stress_score",
            ascending=False
        )
        .iloc[0]
    )

    return {
        "avg_occupancy":
            round(
                state_df["occupancy_rate"].mean(),
                3
            ),

        "avg_icu_utilization":
            round(
                state_df["icu_utilization"].mean(),
                3
            ),

        "avg_available_beds":
            round(
                state_df["available_beds"].mean(),
                2
            ),

        "top_stress_state":
            top_state["state"],

        "top_stress_state_score":
            round(
                top_state["stress_score"],
                3
            ),

        "top_stress_hospital":
            top_hospital["hospital_name"],

        "top_stress_hospital_score":
            round(
                top_hospital["stress_score"],
                3
            )
    }