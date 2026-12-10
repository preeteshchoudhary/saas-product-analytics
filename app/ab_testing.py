import scipy.stats as stats


def run_ab_test(control_conversions, control_total, treatment_conversions, treatment_total):
    if control_total <= 0 or treatment_total <= 0:
        raise ValueError("Both experiment groups need observations.")
    if not (0 <= control_conversions <= control_total and 0 <= treatment_conversions <= treatment_total):
        raise ValueError("Conversion counts must be between zero and group size.")
    rate_con = control_conversions / control_total
    rate_treat = treatment_conversions / treatment_total
    table = [
        [control_conversions, control_total - control_conversions],
        [treatment_conversions, treatment_total - treatment_conversions],
    ]
    if control_conversions + treatment_conversions in (0, control_total + treatment_total):
        return rate_con, rate_treat, rate_treat - rate_con, None, False
    _, p_val, _, expected = stats.chi2_contingency(table)
    if (expected < 5).any():
        _, p_val = stats.fisher_exact(table)
    lift = rate_treat - rate_con
    return rate_con, rate_treat, lift, float(p_val), bool(p_val < 0.05)
