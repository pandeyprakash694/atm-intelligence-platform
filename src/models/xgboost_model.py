"""
src/models/xgboost_model.py — XGBoost Demand Forecasting Model

WHY XGBOOST?
    XGBoost is the industry standard for tabular time series forecasting.
    It handles non-linearities (festival spikes), categorical features,
    and missing values well.
    Most importantly, it's interpretable via SHAP — critical for banking.

WHAT THIS MODULE DOES:
    Trains an XGBoost regressor to predict daily cash demand per ATM.
    Wraps XGBoost in the same interface as all other models in this project.

KEY DESIGN DECISIONS:

    1. We frame forecasting as REGRESSION, not time series.
       Why? Because we've engineered lag/rolling features, the model
       sees "yesterday = X, 7 days ago = Y, is_dashain = 1" and
       just needs to predict tomorrow. No explicit sequence needed.

    2. Hyperparameter tuning with Optuna or GridSearchCV.
       Start with sensible defaults, then tune.

    3. All experiments logged to MLflow:
       - Hyperparameters
       - Train/validation metrics (MAE, RMSE, MAPE)
       - Feature importance
       - Saved model artifact

HYPERPARAMETERS TO TUNE:
    n_estimators     : 100 – 1000 (how many trees)
    max_depth        : 3 – 10 (tree complexity)
    learning_rate    : 0.01 – 0.3
    subsample        : 0.6 – 1.0 (row sampling)
    colsample_bytree : 0.6 – 1.0 (feature sampling)
    min_child_weight : 1 – 10

DEPENDENCIES:
    xgboost, mlflow, joblib, numpy, src.config

WILL BE USED BY:
    src/models/evaluator.py
    src/risk/scoring.py
    src/api/main.py
    notebooks/03_model_experiments.ipynb
"""

import numpy as np
import pandas as pd
import xgboost as xgb
import mlflow
import joblib
from pathlib import Path
from src.config import MLFLOW_EXPERIMENT_NAME, MLFLOW_TRACKING_URI, MODELS_STORE_DIR


class XGBoostDemandModel:
    """
    XGBoost model for ATM cash demand forecasting.

    Usage:
        model = XGBoostDemandModel()
        model.fit(X_train, y_train)
        predictions = model.predict(X_test)
        model.save(MODELS_STORE_DIR / "xgboost_v1.joblib")
    """

    def __init__(self, params: dict = None):
        """
        Args:
            params: XGBoost hyperparameters. If None, uses sensible defaults.
        """
        self.params = params or {
            "n_estimators":     500,
            "max_depth":        6,
            "learning_rate":    0.05,
            "subsample":        0.8,
            "colsample_bytree": 0.8,
            "min_child_weight": 3,
            "objective":        "reg:squarederror",
            "random_state":     42,
            "n_jobs":           -1,
        }
        self.model = None
        self.feature_names: list = []

    def fit(self, X_train: pd.DataFrame, y_train: pd.Series,
            X_val: pd.DataFrame = None, y_val: pd.Series = None) -> None:
        """
        Train the model and log to MLflow.

        Args:
            X_train: feature matrix (output of build_feature_matrix)
            y_train: target — amount_dispensed
            X_val, y_val: optional validation set for early stopping
        """
        # TODO: implement
        # Steps:
        # 1. Store feature names
        # 2. Create xgb.XGBRegressor with self.params
        # 3. Fit with eval_set if validation data provided
        # 4. Log to MLflow
        pass

    def predict(self, X: pd.DataFrame) -> np.ndarray:
        """Return predicted demand values."""
        # TODO: implement
        pass

    def get_feature_importance(self) -> pd.DataFrame:
        """
        Return feature importances as a sorted DataFrame.

        Why this matters:
            Interviewers will ask "which features mattered most?"
            You should be able to say "days_to_dashain ranked #1"
            and explain why that makes business sense.
        """
        # TODO: implement
        pass

    def save(self, path: Path) -> None:
        """Save model artifact to disk."""
        # TODO: implement
        pass

    @classmethod
    def load(cls, path: Path) -> "XGBoostDemandModel":
        """Load model from disk."""
        # TODO: implement
        pass
