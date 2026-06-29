"""
src/features/engineering.py — Feature Engineering

WHY FEATURE ENGINEERING IS THE MOST IMPORTANT FILE:
    Raw data has: date, atm_id, amount_dispensed.
    The model needs: "how many days until Dashain?", "is this a salary day?",
    "what was average demand last 7 days?", "is this ATM in Kathmandu?".
    Feature engineering is where domain expertise becomes model signal.
    This is the file where your banking background matters most.

WHAT THIS MODULE DOES:
    Takes the merged DataFrame from loader.py and produces a feature matrix
    ready for model training or inference.

FEATURES TO BUILD:

    1. Time features (from date column):
        - day_of_week        (0=Monday ... 6=Sunday)
        - is_weekend         (Saturday/Sunday in Nepal = working days, Friday = weekend)
        - week_of_month      (1–5)
        - month              (1–12)
        - quarter            (1–4)
        - is_month_start     (1st of month — salary day effect)
        - is_month_mid       (15th of month — salary day effect)
        - days_to_month_end  (end-of-month spending surge)

    2. Lag features (past demand as predictors):
        - amount_lag_1       (yesterday's amount)
        - amount_lag_7       (same day last week)
        - amount_lag_14      (2 weeks ago)
        - amount_lag_30      (1 month ago)

    3. Rolling window features:
        - amount_rolling_7   (7-day rolling mean)
        - amount_rolling_14  (14-day rolling mean)
        - amount_rolling_30  (30-day rolling mean)
        - amount_rolling_7_std (7-day rolling std — volatility measure)

    4. Calendar/event features (from calendar.py):
        - is_dashain, is_tihar, is_salary_day, is_election, ...
        - days_to_dashain    (how many days until next Dashain)
        - days_since_dashain (demand tail-off after festival)

    5. ATM features (from metadata):
        - atm_type_encoded   (onsite=0, offsite=1)
        - location_encoded   (label encoded city)
        - capacity_normalized (cash_capacity / max_capacity)

    6. Interaction features:
        - is_weekend × location (weekend surge is bigger in urban areas)
        - days_to_festival × atm_type

DESIGN NOTE:
    Keep feature creation functions small and single-purpose.
    Never modify the original DataFrame — always return a new one.
    Log which features were created.

DEPENDENCIES:
    pandas, numpy, src.features.calendar, src.config

WILL BE USED BY:
    src/models/baseline.py
    src/models/xgboost_model.py
    notebooks/02_feature_engineering.ipynb
"""

import pandas as pd
import numpy as np
from src.config import LOOKBACK_DAYS


def add_time_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add day-of-week, month, salary day flags, etc. from the date column."""
    pass


def add_lag_features(df: pd.DataFrame, lags: list = [1, 7, 14, 30]) -> pd.DataFrame:
    """
    Add lag features per ATM.

    IMPORTANT: Compute lags within each ATM group, not across all ATMs.
    Use df.groupby("atm_id")["amount_dispensed"].shift(lag).
    """
    pass


def add_rolling_features(df: pd.DataFrame, windows: list = [7, 14, 30]) -> pd.DataFrame:
    """
    Add rolling mean and std features per ATM.

    Same groupby pattern as lag features.
    """
    pass


def add_atm_features(df: pd.DataFrame) -> pd.DataFrame:
    """Encode ATM type, location, normalize capacity."""
    pass


def build_feature_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """
    Master function — runs all feature engineering steps in order.

    Returns final feature matrix ready for model training.
    Drops rows with NaN values created by lag/rolling features.
    """
    pass
