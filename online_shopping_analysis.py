# online_shopping_analysis.py
# Main script for analyzing online shopping behavior in November–December.

import pandas as pd
import numpy as np
from scipy.stats import binom

# -----------------------------
# STEP 1 — Load Dataset
# -----------------------------
df = pd.read_csv("../data/online_shopping_session_data.csv")

# -----------------------------
# STEP 2 — Normalize Month Values
# -----------------------------
def normalize_month(v):
    if pd.isna(v):
        return np.nan
    s = str(v).strip().lower()
    mapping = {
        "11": "November", "nov": "November", "november": "November",
        "12": "December", "dec": "December", "december": "December"
    }
    return mapping.get(s, None)

df["Month_Norm"] = df["Month"].apply(normalize_month)
df = df[df["Month_Norm"].isin(["November", "December"])]

# -----------------------------
# STEP 3 — Normalize Purchase + Customer Type
# -----------------------------
def map_purchase(v):
    if pd.isna(v): return np.nan
    s = str(v).strip().lower()
    if s in {"true", "1", "yes", "purchase", "purchased"}: return 1
    if s in {"false", "0", "no", "not purchase"}: return 0
    try:
        return 1 if float(s) > 0 else 0
    except:
        return np.nan

def map_customer(v):
    if pd.isna(v): return np.nan
    s = str(v).strip().lower()
    if "return" in s: return "Returning_Customer"
    if "new" in s: return "New_Customer"
    return np.nan

df["Purchase_Flag"] = df["Purchase"].apply(map_purchase)
df["CustomerType_Norm"] = df["CustomerType"].apply(map_customer)

# -----------------------------
# STEP 4 — Purchase Rates
# -----------------------------
purchase_rates = {}
for c in ["Returning_Customer", "New_Customer"]:
    sub = df[df["CustomerType_Norm"] == c]["Purchase_Flag"].dropna()
    purchase_rates[c] = round(sub.mean(), 3) if len(sub) else np.nan

# -----------------------------
# STEP 5 — Correlation
# -----------------------------
ret = df[df["CustomerType_Norm"] == "Returning_Customer"].copy()
duration_cols = [c for c in ret.columns if c.endswith("_Duration")]

usable = []
for c in duration_cols:
    ret[c] = pd.to_numeric(ret[c], errors="coerce")
    if ret[c].dropna().var(ddof=1) > 0:
        usable.append(c)

top_correlation = {"pair": (None, None), "correlation": np.nan}
if len(usable) >= 2:
    corr = ret[usable].corr()
    best_val = None
    best_pair = (None, None)
    for i in range(len(usable)):
        for j in range(i + 1, len(usable)):
            val = corr.iloc[i, j]
            if pd.notna(val):
                if (best_val is None) or (abs(val) > abs(best_val)):
                    best_val = val
                    best_pair = (usable[i], usable[j])
    if best_val is not None:
        top_correlation = {"pair": best_pair, "correlation": round(best_val, 3)}

# -----------------------------
# STEP 6 — Probability of ≥100 Sales
# -----------------------------
p = purchase_rates.get("Returning_Customer", 0) * 1.15
p = min(p, 1.0)
prob_at_least_100_sales = round(binom.sf(99, 500, p), 3) if p > 0 else 0.0

# -----------------------------
# STEP 7 — Save Results
# -----------------------------
with open("../outputs/results_summary.txt", "w") as f:
    f.write(f"purchase_rates = {purchase_rates}\n")
    f.write(f"top_correlation = {top_correlation}\n")
    f.write(f"prob_at_least_100_sales = {prob_at_least_100_sales}\n")

print("✅ Analysis Complete! Results saved to outputs/results_summary.txt")

# -----------------------------
# STEP 8 — Generate Visualization
# -----------------------------
from binomial_plot import plot_binomial_distribution
if not np.isnan(purchase_rates.get("Returning_Customer", np.nan)):
    plot_binomial_distribution(purchase_rates["Returning_Customer"])
