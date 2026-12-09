"""Part 6 running scenario: did firmware 3.2 reduce lockups? Plus the sign-up A/B test.

Run from the code/ folder:  uv run --no-project --with numpy --with scipy \
  --with pandas --with statsmodels python scenario.py
"""
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
import statsmodels.api as sm
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

pd.set_option("display.width", 100)

def header(s):
    print(f"\n==== {s} ====")

# ---------------- Section 33: explore and clean ----------------
header("33 explore")
raw = pd.read_csv("data/fleet.csv", dtype={"firmware": str})
print("rows:", len(raw), " unique devices:", raw.device_id.nunique())
print("exact duplicate rows:", raw.duplicated().sum())
print(raw.describe().round(2).to_string())
print("temps above 40 C:", (raw.avg_temp_c > 40).sum(), sorted(raw.loc[raw.avg_temp_c > 40, "avg_temp_c"].tolist()))
print("hottest plausible readings:", sorted(raw.avg_temp_c[raw.avg_temp_c <= 40])[-3:])
fleet = raw.drop_duplicates().copy()
hot = fleet.avg_temp_c > 40
fleet.loc[hot, "avg_temp_c"] = ((fleet.loc[hot, "avg_temp_c"] - 32) * 5 / 9).round(1)
print("clean rows:", len(fleet), " temp range:", fleet.avg_temp_c.min(), "to", fleet.avg_temp_c.max())
print("lockups per device value counts:\n", fleet.lockups.value_counts().sort_index().to_string())
print("devices by firmware:\n", fleet.firmware.value_counts().to_string())
# The wrong denominator: lockups per device vs per device-day
g = fleet.groupby("firmware").agg(devices=("device_id", "size"), lockups=("lockups", "sum"),
                                   device_days=("days_observed", "sum"),
                                   mean_days=("days_observed", "mean"))
g["per_device"] = g.lockups / g.devices
g["per_1000_dd"] = 1000 * g.lockups / g.device_days
print(g.round(3).to_string())
fleet.to_csv("data/fleet_clean.csv", index=False)

# ---------------- Section 34: estimate with confidence intervals ----------------
header("34 estimate")
def poisson_rate_ci(k, exposure, conf=0.95):
    a = 1 - conf
    lo = stats.chi2.ppf(a / 2, 2 * k) / 2 if k > 0 else 0.0
    hi = stats.chi2.ppf(1 - a / 2, 2 * k + 2) / 2
    return lo / exposure, hi / exposure
for fw, row in g.iterrows():
    lo, hi = poisson_rate_ci(row.lockups, row.device_days)
    print(f"fw {fw}: {row.lockups} lockups / {row.device_days} device-days = "
          f"{1000*row.lockups/row.device_days:.2f} per 1000 dd, 95% CI ({1000*lo:.2f}, {1000*hi:.2f})")
naive_rr = g.loc["3.2", "per_1000_dd"] / g.loc["3.1", "per_1000_dd"]
print(f"naive rate ratio 3.2/3.1 = {naive_rr:.3f}  (=> {100*(1-naive_rr):.0f}% fewer)")
# CI for the rate ratio via log-scale normal approximation
k1, k0 = g.loc["3.2", "lockups"], g.loc["3.1", "lockups"]
se_log = np.sqrt(1 / k1 + 1 / k0)
print("naive RR 95% CI =", np.round(np.exp(np.log(naive_rr) + np.array([-1.96, 1.96]) * se_log), 3))
# per-fleet expected over a year for 10,000 devices
print("lockups per 10,000 devices per 365 days at 3.1 vs 3.2:",
      round(10000 * 365 * g.loc['3.1', 'per_1000_dd'] / 1000), round(10000 * 365 * g.loc['3.2', 'per_1000_dd'] / 1000))

# ---------------- Section 35: test, then find the confounder ----------------
header("35 test")
from statsmodels.stats.rates import test_poisson_2indep
res = test_poisson_2indep(k1, g.loc["3.2", "device_days"], k0, g.loc["3.1", "device_days"], method="score")
print(f"Poisson two-sample test (naive): z={res.statistic:.3f} p={res.pvalue:.2e}")
# permutation test on rate per device-day, shuffling firmware labels
rng = np.random.default_rng(35)
lock = fleet.lockups.to_numpy(); dd = fleet.days_observed.to_numpy(); is_new = (fleet.firmware == "3.2").to_numpy()
def rr(mask):
    return (lock[mask].sum() / dd[mask].sum()) / (lock[~mask].sum() / dd[~mask].sum())
obs = rr(is_new)
perm = np.array([rr(rng.permutation(is_new)) for _ in range(10_000)])
print(f"permutation: observed RR={obs:.3f}; share of shuffles at least as extreme = {(perm <= obs).mean():.4f}")
print("crosstab firmware x hw_rev:\n", pd.crosstab(fleet.hw_rev, fleet.firmware, margins=True).to_string())
print("share on 3.2 by hw_rev:\n", fleet.groupby("hw_rev").firmware.apply(lambda s: (s == "3.2").mean()).round(3).to_string())
strat = fleet.groupby(["hw_rev", "firmware"]).agg(lockups=("lockups", "sum"), dd=("days_observed", "sum"), n=("device_id", "size"))
strat["per_1000_dd"] = 1000 * strat.lockups / strat.dd
print(strat.round(2).to_string())
for hw in ("B", "C"):
    print(f"RR within rev {hw} = {strat.loc[(hw, '3.2'), 'per_1000_dd'] / strat.loc[(hw, '3.1'), 'per_1000_dd']:.3f}")
print("mean temp by firmware:", fleet.groupby("firmware").avg_temp_c.mean().round(2).to_dict())
print("region x firmware share on 3.2:", fleet.groupby("region").firmware.apply(lambda s: (s == "3.2").mean()).round(3).to_dict())

# ---------------- Section 36: Poisson regression ----------------
header("36 regress")
fleet["new_fw"] = (fleet.firmware == "3.2").astype(int)
fleet["rev_c"] = (fleet.hw_rev == "C").astype(int)
fleet["temp20"] = fleet.avg_temp_c - 20
m1 = smf.glm("lockups ~ new_fw", data=fleet, family=sm.families.Poisson(),
             offset=np.log(fleet.days_observed)).fit()
m2 = smf.glm("lockups ~ new_fw + rev_c + temp20", data=fleet, family=sm.families.Poisson(),
             offset=np.log(fleet.days_observed)).fit()
for name, m in (("firmware only", m1), ("adjusted", m2)):
    ci = np.exp(m.conf_int())
    print(f"{name}:")
    for term in m.params.index:
        print(f"   {term:10s} RR={np.exp(m.params[term]):.3f}  95% CI ({ci.loc[term, 0]:.3f}, {ci.loc[term, 1]:.3f})  p={m.pvalues[term]:.2g}")
disp = m2.pearson_chi2 / m2.df_resid
print(f"dispersion (Pearson chi2/df) = {disp:.3f}")
nb = smf.glm("lockups ~ new_fw + rev_c + temp20", data=fleet, family=sm.families.NegativeBinomial(alpha=0.5),
             offset=np.log(fleet.days_observed)).fit()
print(f"neg. binomial check: firmware RR = {np.exp(nb.params['new_fw']):.3f}")
# what would a typical rev B device at 20 C see per year?
base = np.exp(m2.params["Intercept"]) * 365
print(f"model: rev B, 20 C, fw 3.1 -> {base:.2f} lockups/yr; fw 3.2 -> {base*np.exp(m2.params['new_fw']):.2f}")
# interaction check
m3 = smf.glm("lockups ~ new_fw * rev_c + temp20", data=fleet, family=sm.families.Poisson(),
             offset=np.log(fleet.days_observed)).fit()
print(f"interaction new_fw:rev_c p = {m3.pvalues['new_fw:rev_c']:.3f}")

# ---------------- Section 37: the A/B test ----------------
header("37 abtest")
plan = np.ceil(NormalIndPower().solve_power(effect_size=proportion_effectsize(0.046, 0.040), alpha=0.05, power=0.8))
print("planned visitors per arm:", int(plan))
ab = pd.read_csv("data/abtest.csv")
counts = ab.arm.value_counts()
print("visitors per arm:", counts.to_dict())
srm = stats.chisquare(counts.values)
print(f"sample ratio mismatch check: chi2={srm.statistic:.3f} p={srm.pvalue:.3f}")
summ = ab.groupby("arm").converted.agg(["sum", "count", "mean"])
print(summ.round(4).to_string())
z, p = proportions_ztest(summ["sum"].values[::-1], summ["count"].values[::-1])
print(f"two-proportion z (variant vs control) = {z:.3f}, p = {p:.4f}")
lo, hi = confint_proportions_2indep(summ.loc["variant", "sum"], summ.loc["variant", "count"],
                                    summ.loc["control", "sum"], summ.loc["control", "count"], method="newcomb")
diff = summ.loc["variant", "mean"] - summ.loc["control", "mean"]
print(f"difference = {100*diff:.2f} points, 95% CI ({100*lo:.2f}, {100*hi:.2f}) points")
print(f"relative lift = {100*diff/summ.loc['control','mean']:.1f}%")
# daily peeking trace
trace = []
for day in range(1, ab.day.max() + 1):
    sub = ab[ab.day <= day].groupby("arm").converted.agg(["sum", "count"])
    _, pv = proportions_ztest(sub["sum"].values[::-1], sub["count"].values[::-1])
    trace.append((day, pv))
tr = pd.DataFrame(trace, columns=["day", "p"])
tr.to_csv("data/abtest_daily_p.csv", index=False)
print("days with p < 0.05 before day 28:", tr[(tr.p < 0.05) & (tr.day < 28)].day.tolist())
print("p by day (every 4th):", tr.iloc[3::4].round(4).to_dict("records"))
