"""Every number in Appendix D (answers to the Try It Yourself exercises).

Run from the code/ folder after make_data.py and scenario.py:
  uv run --no-project --with numpy --with scipy --with pandas --with statsmodels python answers.py
"""
from fractions import Fraction as F
from itertools import product
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.power import TTestIndPower, NormalIndPower
from statsmodels.stats.proportion import (proportions_ztest, proportion_effectsize,
                                          confint_proportions_2indep)

def sec(n):
    print(f"\n--- Section {n} ---")

cur = np.array([42, 40, 41, 43, 40, 95, 41])
sec(6); print("mean", round(cur.mean(), 2), "median", np.median(cur))
sec(7); print("sample SD", round(cur.std(ddof=1), 2), "pop SD", round(cur.std(ddof=0), 2),
              "Q1,Q3", np.percentile(cur, [25, 75]), "IQR", np.subtract(*np.percentile(cur, [75, 25])))
sec(8); q1, q3 = np.percentile(cur, [25, 75]); print("fences", q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1))
sec(9); print("z resistor", (1023 - 1000) / 10, "z cell", round((4.60 - 4.20) / 0.15, 2))

sec(11)
rolls = list(product(range(1, 7), repeat=2))
print("P(sum>=10)", F(sum(a + b >= 10 for a, b in rolls), 36))
rng = np.random.default_rng(11); r = rng.integers(1, 7, (100_000, 2)); print("sim", (r.sum(1) >= 10).mean())
print("all up", round(0.99 ** 3, 6), "at least one", round(1 - 0.01 ** 3, 6))
sec(12); print("P(day|OK)", F(588, 970), round(588 / 970, 4), " two aces", F(4, 52) * F(3, 51), round(4 / 52 * 3 / 51, 5))
sec(13)
prev, sens, fpr = 0.001, 0.99, 0.01
print("per 100k: defective", 100_000 * prev, "flagged defective", 100_000 * prev * sens,
      "false flags", round(100_000 * (1 - prev) * fpr, 1))
print("PPV", round(sens * prev / (sens * prev + fpr * (1 - prev)), 4))
sec(14)
k = np.arange(4); pk = stats.binom.pmf(k, 3, 0.5)
print("pmf", [F(int(round(p * 8)), 8) for p in pk], "E", (k * pk).sum(), "Var", ((k - 1.5) ** 2 * pk).sum())
rng = np.random.default_rng(14); h = rng.integers(0, 2, (100_000, 3)).sum(1); print("sim", h.mean(), round(h.var(), 3))
sec(15)
print("P(0 of 50)", round(stats.binom.pmf(0, 50, 0.02), 4), "P(>=3)", round(stats.binom.sf(2, 50, 0.02), 4))
print("P(>=5 | 2/h)", round(stats.poisson.sf(4, 2), 4), "P(0)", round(stats.poisson.pmf(0, 2), 4))
sec(16)
print("out of spec", round(1 - (stats.norm.cdf(10.04, 10, 0.02) - stats.norm.cdf(9.96, 10, 0.02)), 4))
print("fail in 1000 h", round(1 - np.exp(-1000 / 5000), 4))
sec(17)
rng = np.random.default_rng(17); m = rng.exponential(2, (10_000, 100)).mean(1)
print("theory", 2 / np.sqrt(100), "sim", round(m.std(ddof=1), 3))
m2 = rng.exponential(2, (10_000, 2)).mean(1); print("skew of means of 2", round(stats.skew(m2), 2))

sec(18); print("SE", 4 / np.sqrt(25), "n to halve", 4 * 25, "SE prop", round(np.sqrt(0.092 * 0.908 / 500), 4))
sec(19)
v = np.array([3.29, 3.31, 3.30, 3.33, 3.28, 3.30, 3.32, 3.31])
se = v.std(ddof=1) / np.sqrt(v.size)
print("mean", round(v.mean(), 4), "SD", round(v.std(ddof=1), 4), "SE", round(se, 4),
      "CI", np.round(stats.t.interval(0.95, v.size - 1, loc=v.mean(), scale=se), 3))
sec(20); print("two-sided", round(stats.binomtest(60, 100, 0.5).pvalue, 4),
               "one-sided", round(stats.binomtest(60, 100, 0.5, alternative="greater").pvalue, 4))
sec(21)
pw = TTestIndPower()
print("d=0.3", round(pw.solve_power(effect_size=0.3, alpha=0.05, power=0.8), 1),
      "d=0.15", round(pw.solve_power(effect_size=0.15, alpha=0.05, power=0.8), 1))
sec(22)
z, p = proportions_ztest([30, 18], [1000, 1000]); print("z", round(z, 3), "p", round(p, 4), "z^2", round(z * z, 3))
c2 = stats.chi2_contingency([[30, 970], [18, 982]], correction=False); print("chi2", round(c2[0], 3), "p", round(c2[1], 4))
sec(23)
s1 = np.array([52, 48, 50, 55, 49, 51]); s2 = np.array([47, 45, 49, 46, 44, 48])
print("Welch p", round(stats.ttest_ind(s1, s2, equal_var=False).pvalue, 4), "MW p", round(stats.mannwhitneyu(s1, s2).pvalue, 4))
sec(24)
lat = np.array([112, 98, 105, 120, 101, 97, 130, 108, 99, 104, 115, 960])
rm = stats.bootstrap((lat,), np.mean, n_resamples=10_000, method="percentile", random_state=2026)
rmed = stats.bootstrap((lat,), np.median, n_resamples=10_000, method="percentile", random_state=2026)
print("mean CI", rm.confidence_interval, "median CI", rmed.confidence_interval)

sec(25); print("r", round(stats.pearsonr([1, 2, 3, 4, 5], [2, 4, 5, 4, 5])[0], 3))
sec(26)
for t, d in {"X": ((45, 50), (75, 250)), "Y": ((170, 200), (25, 100))}.items():
    (a, b), (c, e) = d
    print(t, f"simple {a/b:.0%} complex {c/e:.0%} all {(a+c)}/{(b+e)} = {(a+c)/(b+e):.0%}")
sec(27)
f = stats.linregress([1, 2, 3, 4, 5], [2.1, 3.9, 6.2, 7.8, 10.1])
print("slope", round(f.slope, 3), "intercept", round(f.intercept, 3), "R2", round(f.rvalue ** 2, 4), "y(6)", round(f.intercept + 6 * f.slope, 2))
sec(28); print("runtime", round(9.086 + 0.059 * 20 - 0.486 * 3, 3), "OR per 5C", round(np.exp(5 * 0.1589), 2))
sec(29)
for a, b in [(10, 2), (91, 11)]:
    d = stats.beta(a, b)
    print(f"Beta({a},{b}) mean {d.mean():.3f} CrI {np.round(d.ppf([0.025, 0.975]), 3)} P(p>0.85) {d.sf(0.85):.3f}")
sec(30)
print("MTBF", 9000 / 3, "P(500 h)", round(np.exp(-500 / 3000), 4))
r = np.array([2.503, 2.497, 2.501, 2.499]); print("mean", r.mean(), "SD", round(r.std(ddof=1), 4), "SE", round(r.std(ddof=1) / 2, 4))
sec(31)
print("n per arm 10->11%", int(np.ceil(NormalIndPower().solve_power(effect_size=proportion_effectsize(0.11, 0.10), alpha=0.05, power=0.8))))
print("P(>=1 FP of 10)", round(1 - 0.95 ** 10, 3), "Bonferroni", 0.05 / 10)

fleet = pd.read_csv("data/fleet_clean.csv", dtype={"firmware": str})
def rate_ci(k, e):
    return 1000 * k / e, 1000 * stats.chi2.ppf(0.025, 2 * k) / 2 / e, 1000 * stats.chi2.ppf(0.975, 2 * k + 2) / 2 / e
sec(33)
g = fleet.groupby("region").agg(l=("lockups", "sum"), dd=("days_observed", "sum"))
print((1000 * g.l / g.dd).round(2).to_dict())
sec(34)
c = fleet[fleet.hw_rev == "C"]; print("rev C", np.round(rate_ci(c.lockups.sum(), c.days_observed.sum()), 2))
sec(35)
s = fleet.groupby(["region", "firmware"]).agg(l=("lockups", "sum"), dd=("days_observed", "sum")); s["r"] = s.l / s.dd
print({r: round(s.loc[(r, "3.2"), "r"] / s.loc[(r, "3.1"), "r"], 3) for r in ("north", "central", "south")})
sec(36)
fleet["new_fw"] = (fleet.firmware == "3.2").astype(int); fleet["rev_c"] = (fleet.hw_rev == "C").astype(int)
m = smf.glm("lockups ~ new_fw + rev_c", data=fleet, family=sm.families.Poisson(), offset=np.log(fleet.days_observed)).fit()
print("RR", round(np.exp(m.params["new_fw"]), 3), "CI", np.round(np.exp(m.conf_int().loc["new_fw"].values), 3))
sec(37)
ab = pd.read_csv("data/abtest.csv")
for D in (8, 28):
    sub = ab[ab.day <= D].groupby("arm").converted.agg(["sum", "count"])
    z, p = proportions_ztest([sub.loc["variant", "sum"], sub.loc["control", "sum"]], [sub.loc["variant", "count"], sub.loc["control", "count"]])
    lo, hi = confint_proportions_2indep(sub.loc["variant", "sum"], sub.loc["variant", "count"],
                                        sub.loc["control", "sum"], sub.loc["control", "count"], method="newcomb")
    rates = (sub["sum"] / sub["count"]).round(4).to_dict()
    print(f"days 1-{D}: {rates} p={p:.4f} CI=({100*lo:.2f}, {100*hi:.2f}) points, width {100*(hi-lo):.2f}")
sec(38); print("extra sign-ups per month", round(1300 * 30 * (880 / 18414 - 725 / 18287)))
sec(40)
print("overall", 13 / 550, "Fisher p", round(stats.fisher_exact([[10, 490], [3, 47]]).pvalue, 4),
      "z-test p", round(proportions_ztest([10, 3], [500, 50])[1], 4))
