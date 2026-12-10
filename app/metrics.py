import pandas as pd


def active_mrr(subs, as_of):
    day = pd.Timestamp(as_of).normalize()
    active = (subs["start_date"] <= day) & (subs["end_date"].isna() | (subs["end_date"] > day))
    return float(subs.loc[active, "mrr"].sum())


def ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def engagement_metrics(users, events, sessions, subs):
    day = sessions["start_time"].max().normalize()
    days = sessions["start_time"].dt.normalize()
    dau = sessions.loc[days == day, "user_id"].nunique()
    mau = sessions.loc[days.between(day - pd.Timedelta(days=29), day), "user_id"].nunique()
    activated = set(events.loc[events["event_type"] == "onboarding_complete", "user_id"])
    total = users["user_id"].nunique()
    eligible = users.loc[users["signup_date"] <= day - pd.Timedelta(days=30), ["user_id", "signup_date"]]
    joined = sessions[["user_id", "start_time"]].merge(eligible, on="user_id")
    age = (joined["start_time"].dt.normalize() - joined["signup_date"].dt.normalize()).dt.days
    retained = joined.loc[age == 30, "user_id"].nunique()
    period_start = day - pd.Timedelta(days=29)
    opening = subs[(subs["start_date"] < period_start) & (subs["end_date"].isna() | (subs["end_date"] >= period_start))]
    lost = opening.loc[opening["end_date"].between(period_start, day), "subscription_id"].nunique()
    return {
        "as_of": day,
        "users": total,
        "mrr": active_mrr(subs, day),
        "dau": dau,
        "activation": ratio(len(activated.intersection(users["user_id"])), total),
        "d30": ratio(retained, eligible["user_id"].nunique()),
        "churn": ratio(lost, opening["subscription_id"].nunique()),
        "stickiness": ratio(dau, mau),
    }


def experiment_counts(assignments, outcomes, experiment):
    assigned = assignments.loc[assignments["experiment_name"] == experiment,
                               ["user_id", "variant", "assigned_date"]].drop_duplicates()
    if assigned["user_id"].duplicated().any():
        raise ValueError("A user has conflicting experiment assignments.")
    eligible = assigned.merge(outcomes[["user_id", "outcome_date"]], on="user_id", how="left")
    converted = set(eligible.loc[eligible["outcome_date"] >= eligible["assigned_date"], "user_id"])
    results = []
    for variant in ("control", "treatment"):
        group = set(assigned.loc[assigned["variant"] == variant, "user_id"])
        results.extend([len(group & converted), len(group)])
    return tuple(results)
