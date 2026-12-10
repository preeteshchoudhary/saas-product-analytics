import plotly.express as px
import plotly.graph_objects as go
import pandas as pd


def plot_mrr_trend(subs):
    starts = pd.to_datetime(subs["start_date"])
    ends = pd.to_datetime(subs["end_date"])
    first = starts.min()
    last = max(starts.max(), ends.max()) if ends.notna().any() else starts.max()
    months = pd.period_range(first, last, freq="M") if pd.notna(first) else []
    rows = []
    for month in months:
        snapshot = month.end_time.normalize()
        active = (starts <= snapshot) & (ends.isna() | (ends > snapshot))
        rows.append({"month": str(month), "mrr": subs.loc[active, "mrr"].sum()})
    trend = pd.DataFrame(rows, columns=["month", "mrr"])
    return px.line(trend, x="month", y="mrr", title="Month-end active subscription MRR",
                   markers=True, color_discrete_sequence=["#2A9D8F"])


def plot_funnel(events):
    steps = ["signup", "onboarding_start", "onboarding_complete", "feature_use", "payment_success"]
    counts = events.groupby("event_type")["user_id"].nunique().reindex(steps, fill_value=0)
    fig = go.Figure(go.Bar(x=counts.values, y=counts.index, orientation="h",
                           marker={"color": "#2A9D8F"}))
    fig.update_layout(title="Distinct users by recorded event (not a sequential funnel)",
                      yaxis={"autorange": "reversed"}, xaxis_title="Unique users")
    return fig
