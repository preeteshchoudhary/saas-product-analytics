from pathlib import Path

import pandas as pd
import streamlit as st

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


@st.cache_data
def load_data():
    users = pd.read_csv(DATA_DIR / "users.csv", parse_dates=["signup_date"])
    events = pd.read_csv(DATA_DIR / "events.csv", parse_dates=["event_timestamp"])
    sessions = pd.read_csv(DATA_DIR / "sessions.csv", parse_dates=["start_time", "end_time"])
    subs = pd.read_csv(DATA_DIR / "subscriptions.csv", parse_dates=["start_date", "end_date"])
    ab_tests = pd.read_csv(DATA_DIR / "ab_tests.csv", parse_dates=["assigned_date"])
    return users, events, sessions, subs, ab_tests
