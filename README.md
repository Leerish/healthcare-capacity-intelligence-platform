# Healthcare Capacity Intelligence Platform

## Overview

Healthcare organizations require timely insights into hospital capacity, ICU utilization, and future occupancy trends to support operational planning and resource allocation.

This project analyzes over 1 million hospital capacity records and provides a complete healthcare intelligence platform with analytics, forecasting, and API-driven insights.

## Key Features

* Healthcare KPI Engineering
* Occupancy Rate Analysis
* ICU Utilization Analysis
* Healthcare Stress Index
* State-Level Intelligence
* Hospital-Level Intelligence
* Occupancy Forecasting
* FastAPI Backend
* Tableau Dashboards

## Dataset

Source: HealthData.gov Hospital Capacity Dataset

Records Analyzed: 1,045,406+

Time Range: December 2019 – April 2024

## Forecasting Results

| Model   | MAE    | RMSE   |
| ------- | ------ | ------ |
| Prophet | 0.0245 | 0.0273 |
| XGBoost | 0.0063 | 0.0082 |

XGBoost achieved approximately 74% lower forecasting error compared to Prophet.

## API Endpoints

* GET /summary
* GET /states
* GET /hospitals/top-stress
* GET /forecast
* GET /forecast/next-week
* GET /forecast/next-12-weeks

## Tech Stack

* Python
* Pandas
* NumPy
* XGBoost
* Prophet
* FastAPI
* Tableau

## Business Impact

The platform enables proactive healthcare capacity planning by identifying stressed hospitals, monitoring ICU utilization, and forecasting future occupancy trends.
