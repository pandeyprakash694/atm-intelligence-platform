"""
    We will use this file to build a dashboard for our application using streamlit. 
    The dashboard will provide a user-friendly interface to visualize  and interact with the data processed by our 
    application.
    
    It will include various components such as charts, tables, and filters to allow users to explore 
    the data effectively.
    
    
    WHAT THIS DASHBOARD SHOWS:

    Page 1 — Network Overview (Home):
        - KPI cards: total ATMs, high-risk count, overstocked count, avg demand
        - Map of all ATMs coloured by risk level (Folium + streamlit-folium)
        - Risk distribution bar chart

    Page 2 — ATM Detail:
        - Select ATM from dropdown
        - 90-day historical demand chart
        - 7-day forecast with confidence bands
        - Current balance gauge
        - Cash-out probability meter
        - SHAP feature importance chart (why this prediction?)

    Page 3 — Replenishment Routes:
        - Map showing recommended truck routes
        - Route table (truck, ATMs, distance, time)
        - Priority list of ATMs to refill

    Page 4 — Model Performance:
        - Comparison table: Baseline vs XGBoost vs LightGBM
        - Actual vs predicted chart
        - MAPE by ATM type, by festival period
        
        
    Design:
        Call the FastAPI endpoints instead of loading models directly.
        This way the dashboard is decoupled from ML code.
        In production, the dashboard and API run as separate services.
        
    DEPENDENCIES:
        streamlit, plotly, folium, streamlit-folium, requests, pandas

    HOW TO RUN:
        streamlit run dashboard/app.py
        
"""

import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import st_folium
import plotly.graph_objects as go

API_BASE_URL = "http://localhost:8000" 

st.set_page_config(
    page_title = "ATM INtelligenece Platform",
    page_icon = "🏧",
    layout = "wide",
)

# -- Navigation --

page = st.sidebar.selectbox(
    "Navigation",
    ["Network Overview", "ATM Detail", "Replenishment Routes", "Model Performance"],
)
 
 
# -- PAGES --

if page == "Network Overview":
    st.title("ATM Network Overview")
    # We will implemen the KPI dashboard, map, and risk distribution chart here.
    
elif page == "ATM Detail":
    st.title("ATM Detail")
    # We will implement the ATMM selector, fastcast chart, current balance gauge, cash-out probability meter, and SHAP feature importance chart here.   

elif page == "Replenishment Routes":
    st.title("Replenishment Routes")
    # We will implement the map showing recommended truck routes, route table, and priority list of ATMs to refill here.
    
elif page == "Model Performance":
    st.title("Model Performance")
    # We will implement the comparison table, actual vs predicted chart, and MAPE by ATM type and festival period here.