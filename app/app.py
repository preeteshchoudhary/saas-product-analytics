import pandas as pd
import streamlit as st

from ab_testing import run_ab_test
from data_loader import load_data
from metrics import engagement_metrics, experiment_counts
from visualizations import plot_funnel, plot_mrr_trend

st.set_page_config(page_title="SaaS Product Analytics", layout="wide")
users, events, sessions, subs, ab_tests = load_data()
st.sidebar.title("SaaS Analytics")
page = st.sidebar.radio("Navigation", ["Executive Dashboard", "Funnel Analysis", "A/B Testing", "Metrics Health"])
st.sidebar.caption("Preetesh Choudhary | Product Analytics Portfolio")
st.sidebar.info("Synthetic dataset • Exploratory analysis")

@st.cache_data
def summarize(users, events, sessions, subs):
    return engagement_metrics(users, events, sessions, subs)

metrics = summarize(users, events, sessions, subs)

def pct(value):
    return "N/A" if value is None else f"{value:.2%}"

if page == "Executive Dashboard":
    st.title("Executive Dashboard")
    st.caption(f"Subscription and engagement snapshot as of {metrics['as_of'].date()} (latest session date).")
    a, b, c = st.columns(3)
    a.metric("Total dataset users", f"{metrics['users']:,}")
    b.metric("Active MRR", f"${metrics['mrr']:,.2f}")
    c.metric("Latest DAU", f"{metrics['dau']:,}")
    st.plotly_chart(plot_mrr_trend(subs), use_container_width=True)
elif page == "Funnel Analysis":
    st.title("Product Journey")
    st.caption("Distinct users per recorded event; counts do not establish ordered conversion.")
    st.plotly_chart(plot_funnel(events), use_container_width=True)
    st.info("Payment events are not reliably generated in this dataset. Paid subscription records are available separately; a missing event is not proof of a funnel drop-off.")
elif page == "A/B Testing":
    st.title("A/B Test Explorer")
    experiment = st.selectbox("Experiment", ["New Onboarding Flow", "Pricing Page Redesign"])
    if experiment == "New Onboarding Flow":
        key = "new_onboarding_flow"
        outcomes = events.loc[events["event_type"] == "onboarding_complete", ["user_id", "event_timestamp"]].rename(columns={"event_timestamp": "outcome_date"})
        st.caption("Outcome: recorded onboarding completion on or after assignment.")
    else:
        key = "pricing_page_redesign"
        outcomes = subs.loc[subs["mrr"] > 0, ["user_id", "start_date"]].rename(columns={"start_date": "outcome_date"})
        st.caption("Outcome: paid subscription starting on or after assignment.")
    counts = experiment_counts(ab_tests, outcomes, key)
    try:
        control, treatment, lift, p_value, significant = run_ab_test(*counts)
        a, b, c = st.columns(3)
        a.metric("Control conversion", pct(control))
        b.metric("Treatment conversion", pct(treatment))
        c.metric("Absolute lift", f"{lift * 100:+.2f} pp")
        st.dataframe(pd.DataFrame({"Group": ["Control", "Treatment"], "Conversions": [counts[0], counts[2]], "Assigned users": [counts[1], counts[3]]}), hide_index=True)
        if p_value is None:
            st.info("No outcome variation; significance test is not informative.")
        else:
            st.write(f"P-value: {p_value:.5f}")
            st.write("Statistically significant at 5%." if significant else "Not statistically significant at 5%.")
    except ValueError as exc:
        st.warning(str(exc))
    st.info("Exploratory synthetic outcomes with variable follow-up, not a causal estimate or a production shipping recommendation.")
else:
    st.title("Business Metrics Health")
    rows = [
        ("Recorded activation", metrics["activation"], "Users with an onboarding-complete event / all users"),
        ("Exact D30 retention", metrics["d30"], "Eligible signup users with a session on day 30"),
        ("30-day subscription churn", metrics["churn"], "Opening subscriptions ending in the latest 30 days"),
        ("DAU / trailing 30-day MAU", metrics["stickiness"], "Latest-day active users / trailing 30-day active users"),
    ]
    st.dataframe(pd.DataFrame([{"Metric": name, "Value": pct(value), "Definition": desc} for name, value, desc in rows]), hide_index=True, use_container_width=True)
    st.caption("Metrics are computed from the included CSVs; missing events and synthetic data limit interpretation.")
