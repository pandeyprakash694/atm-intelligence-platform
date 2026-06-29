"""
src/risk/scoring.py — Cash-Out Risk Scoring

WHY RISK SCORING IS SEPARATE FROM FORECASTING:
    Forecasting answers: "how much cash will be needed?"
    Risk scoring answers: "will this ATM run out before the next refill?"
    These are different questions and different model outputs.
    Keeping them separate makes each easier to improve independently.

WHAT THIS MODULE DOES:
    Takes demand forecasts + current ATM state and computes:
    1. Cash-out probability (0.0 to 1.0)
    2. Estimated hours until empty
    3. Risk category (HIGH / MEDIUM / LOW)
    4. Recommended refill urgency

CASH-OUT PROBABILITY CALCULATION:
    Given:
        current_balance  : NPR currently in ATM
        daily_forecast   : predicted demand for next N days
        next_refill_date : scheduled refill date

    Method:
        1. Simulate balance drawdown day by day using forecasts.
        2. Add uncertainty bounds using forecast confidence intervals.
        3. Probability = fraction of Monte Carlo scenarios where balance hits 0.

    Simple version (start here):
        days_until_refill = (next_refill_date - today).days
        projected_demand  = sum(daily_forecast[:days_until_refill])
        risk_ratio        = projected_demand / current_balance
        cashout_prob      = sigmoid(risk_ratio - 1)  # 0 if balance covers demand, →1 if not

OVERSTOCK DETECTION:
    An ATM is overstocked when:
        current_balance / cash_capacity > OVERSTOCK_THRESHOLD (0.90)
    AND
        projected_demand_7_days < current_balance * 0.3
    This means: the ATM is nearly full and won't need a refill for days.
    Overstocked ATMs represent idle cash that could be deployed elsewhere.

FUNCTIONS TO IMPLEMENT:

    compute_cashout_probability(current_balance, forecasts, days_until_refill) -> float

    compute_risk_category(probability) -> str
        Returns "HIGH", "MEDIUM", or "LOW" based on config thresholds.

    score_all_atms(atm_states_df, forecast_df) -> pd.DataFrame
        Returns a DataFrame with one row per ATM:
            atm_id, current_balance, cashout_probability, risk_category,
            estimated_hours_remaining, is_overstocked, recommendation

DEPENDENCIES:
    numpy, pandas, src.config

WILL BE USED BY:
    src/api/main.py
    dashboard/app.py
"""

import numpy as np
import pandas as pd
from src.config import CASHOUT_RISK_HIGH, CASHOUT_RISK_MEDIUM, OVERSTOCK_THRESHOLD


def compute_cashout_probability(
    current_balance: float,
    daily_forecasts: list,
    days_until_refill: int,
) -> float:
    """
    Estimate probability that ATM runs out of cash before next refill.

    Args:
        current_balance  : current NPR in the ATM
        daily_forecasts  : list of predicted daily demand (NPR) for next N days
        days_until_refill: days until scheduled cash replenishment

    Returns:
        float between 0.0 and 1.0
    """
    # TODO: implement
    pass


def compute_risk_category(probability: float) -> str:
    """
    Map probability to business action category.

    Returns:
        "HIGH"   if probability >= CASHOUT_RISK_HIGH   → dispatch now
        "MEDIUM" if probability >= CASHOUT_RISK_MEDIUM → schedule within 24h
        "LOW"    otherwise                              → monitor
    """
    # TODO: implement
    pass


def is_overstocked(current_balance: float, cash_capacity: float,
                   forecast_7d: float) -> bool:
    """
    Return True if ATM is carrying excessive idle cash.

    Conditions:
        - current_balance / cash_capacity > OVERSTOCK_THRESHOLD
        - 7-day forecast demand < 30% of current balance
    """
    # TODO: implement
    pass


def score_all_atms(atm_states: pd.DataFrame, forecasts: pd.DataFrame) -> pd.DataFrame:
    """
    Produce a full risk report for all ATMs.

    Args:
        atm_states : DataFrame with columns [atm_id, current_balance, cash_capacity,
                     next_refill_date, atm_type, location]
        forecasts  : DataFrame with columns [atm_id, date, predicted_demand]

    Returns:
        DataFrame with one row per ATM containing risk scores and recommendations.
    """
    # TODO: implement
    pass
