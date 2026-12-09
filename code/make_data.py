"""Simulate the running-scenario data (Part 6) with fixed seeds.

Writes data/fleet.csv (one row per device, with a few deliberate messes)
and data/abtest.csv (one row per visitor). Re-running gives identical files.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(20261214)

# ---- Fleet telemetry: lockups per device over a 90-day window ----
N = 2400
hw = rng.choice(["B", "C"], size=N, p=[0.55, 0.45])
region = rng.choice(["north", "central", "south"], size=N, p=[0.35, 0.40, 0.25])
base_temp = {"north": 14.0, "central": 20.0, "south": 27.0}
temp = np.array([base_temp[r] for r in region]) + rng.normal(0, 2.5, N)
# Staged rollout: rev C boards got firmware 3.2 first (not random!)
p_new = np.where(hw == "C", 0.75, 0.35)
fw = np.where(rng.uniform(size=N) < p_new, "3.2", "3.1")
days = rng.integers(30, 91, size=N)                 # devices joined at different times
# True model: lockups per device-day
base_rate = 0.004
rate = base_rate * np.exp(np.log(0.70) * (fw == "3.2")      # true firmware effect: 30% fewer
                          + np.log(0.60) * (hw == "C")        # newer boards fail less
                          + 0.04 * (temp - 20))               # heat makes it worse
lockups = rng.poisson(rate * days)

fleet = pd.DataFrame({
    "device_id": [f"PIP-{i:05d}" for i in range(1, N + 1)],
    "hw_rev": hw, "firmware": fw, "region": region,
    "avg_temp_c": temp.round(1), "days_observed": days, "lockups": lockups,
})
# Deliberate messes for section 33:
f_rows = rng.choice(N, 6, replace=False)                   # six temps logged in Fahrenheit
fleet.loc[f_rows, "avg_temp_c"] = (fleet.loc[f_rows, "avg_temp_c"] * 9 / 5 + 32).round(1)
dupes = fleet.sample(3, random_state=7)                    # three rows uploaded twice
fleet = pd.concat([fleet, dupes]).sample(frac=1, random_state=11).reset_index(drop=True)
fleet.to_csv("data/fleet.csv", index=False)

# ---- Website A/B test: sign-up conversion ----
rng = np.random.default_rng(424242)
visitors_per_day = 1300
days_run = 28
rows = []
uid = 0
for day in range(1, days_run + 1):
    n_today = rng.poisson(visitors_per_day)
    arm = rng.choice(["control", "variant"], size=n_today)
    p = np.where(arm == "variant", 0.046, 0.040)
    conv = (rng.uniform(size=n_today) < p).astype(int)
    for a, c in zip(arm, conv):
        uid += 1
        rows.append((f"v{uid:06d}", day, a, c))
ab = pd.DataFrame(rows, columns=["visitor_id", "day", "arm", "converted"])
ab.to_csv("data/abtest.csv", index=False)
print("fleet rows:", len(fleet), " abtest rows:", len(ab))
