"""Part 4 examples: inference (sections 18-24)."""
import numpy as np
from scipy import stats
from statsmodels.stats.proportion import proportions_ztest, proportion_confint
from statsmodels.stats.power import TTestIndPower, NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

battery = np.array([9.6, 10.4, 9.1, 9.9, 10.2, 9.4, 9.7, 10.1, 9.3, 9.8, 9.5, 10.0])

# 18: estimate and standard error
n = battery.size
m, s = battery.mean(), battery.std(ddof=1)
se = s / np.sqrt(n)
print(f"18: n={n} mean={m:.3f} sd={s:.3f} se={se:.3f}")
print("18: n needed for se 0.05 =", int(np.ceil((s / 0.05) ** 2)))

# 19: 95% t confidence interval
tcrit = stats.t.ppf(0.975, n - 1)
print(f"19: t* = {tcrit:.3f}  CI = ({m - tcrit*se:.2f}, {m + tcrit*se:.2f})")
print("19: scipy CI =", np.round(stats.t.interval(0.95, n - 1, loc=m, scale=se), 2))
# coverage simulation
rng = np.random.default_rng(7)
cover = 0
for _ in range(10_000):
    x = rng.normal(10, 0.4, n)
    lo, hi = stats.t.interval(0.95, n - 1, loc=x.mean(), scale=x.std(ddof=1) / np.sqrt(n))
    cover += lo <= 10 <= hi
print("19: coverage of 10,000 simulated CIs =", cover / 10_000)
# proportion CI: 46 of 500 users hit an error
print("19: Wilson CI 46/500 =", np.round(proportion_confint(46, 500, method="wilson"), 4))

# 20: one-sample t-test against the 10-hour spec
t, p = stats.ttest_1samp(battery, 10.0)
print(f"20: t = {t:.3f}  two-sided p = {p:.4f}")
t1, p1 = stats.ttest_1samp(battery, 10.0, alternative="less")
print(f"20: one-sided p (mean < 10) = {p1:.4f}")

# 21: power and sample size
pw = TTestIndPower()
print("21: n per group for d=0.5, power 0.8 =", round(pw.solve_power(effect_size=0.5, alpha=0.05, power=0.8), 1))
print("21: n per group for d=0.2 =", round(pw.solve_power(effect_size=0.2, alpha=0.05, power=0.8), 1))
print("21: power with n=20/group, d=0.5 =", round(pw.power(effect_size=0.5, nobs1=20, alpha=0.05), 3))
d_batt = (m - 10.0) / s
print(f"21: Cohen's d for battery vs spec = {d_batt:.3f}")

# 22: two-sample Welch t-test, two suppliers (battery hours)
A = np.array([9.6, 10.4, 9.1, 9.9, 10.2, 9.4, 9.7, 10.1, 9.3, 9.8])
B = np.array([10.3, 10.6, 9.9, 10.8, 10.1, 10.5, 10.0, 10.7, 10.2, 10.4])
t2, p2 = stats.ttest_ind(B, A, equal_var=False)
print(f"22: mean A={A.mean():.2f} B={B.mean():.2f} diff={B.mean()-A.mean():.2f}  Welch t={t2:.3f} p={p2:.5f}")
pooled = np.sqrt((A.var(ddof=1) + B.var(ddof=1)) / 2)
print(f"22: Cohen's d = {(B.mean()-A.mean())/pooled:.2f}")
res = stats.ttest_ind(B, A, equal_var=False)
print("22: 95% CI for difference =", np.round(res.confidence_interval(), 3))
# paired: same 8 boards measured before and after a firmware change (mA)
before = np.array([41.2, 39.8, 42.5, 40.1, 43.0, 41.7, 40.6, 42.2])
after = np.array([40.1, 39.5, 41.0, 39.9, 41.8, 40.9, 40.2, 41.1])
tp, pp = stats.ttest_rel(before, after)
print(f"22: paired mean diff={np.mean(before-after):.3f}  t={tp:.3f} p={pp:.5f}")
tu, pu = stats.ttest_ind(before, after)
print(f"22: (wrongly) unpaired p={pu:.4f}")
# two proportions: errors in old vs new app build
z, pz = proportions_ztest([46, 29], [500, 500])
print(f"22: two-proportion z={z:.3f} p={pz:.4f}")
# chi-square: defects by shift
chi2, pc, dof, exp = stats.chi2_contingency([[12, 588], [18, 382]], correction=False)
print(f"22: chi2={chi2:.3f} dof={dof} p={pc:.4f}  expected defects day/night = {exp[0][0]:.1f}/{exp[1][0]:.1f}")
# goodness of fit: is a die fair? 120 rolls
obs = [14, 22, 18, 25, 16, 25]
cg, pg = stats.chisquare(obs)
print(f"22: die chi2={cg:.2f} p={pg:.4f}")

# 23: ANOVA and nonparametric
s1 = np.array([52, 48, 50, 55, 49, 51])
s2 = np.array([47, 45, 49, 46, 44, 48])
s3 = np.array([53, 56, 51, 54, 57, 52])
F, pa = stats.f_oneway(s1, s2, s3)
print(f"23: means {s1.mean():.1f} {s2.mean():.1f} {s3.mean():.1f}  F={F:.2f} p={pa:.6f}")
tk = stats.tukey_hsd(s1, s2, s3)
print("23: Tukey p-values:\n", np.round(tk.pvalue, 4))
H, pk = stats.kruskal(s1, s2, s3)
print(f"23: Kruskal-Wallis H={H:.2f} p={pk:.4f}")
fast = np.array([88, 92, 95, 90, 87, 410, 93, 91])
slow = np.array([97, 101, 99, 104, 96, 100, 98, 102])
print("23: Welch p =", round(stats.ttest_ind(fast, slow, equal_var=False).pvalue, 4),
      " Mann-Whitney p =", round(stats.mannwhitneyu(fast, slow).pvalue, 4))

# 24: bootstrap and permutation
latency = np.array([112, 98, 105, 120, 101, 97, 130, 108, 99, 104, 115, 960])
rng = np.random.default_rng(2026)
boots = np.array([np.median(rng.choice(latency, latency.size)) for _ in range(10_000)])
print("24: bootstrap 95% CI for median =", np.percentile(boots, [2.5, 97.5]))
r = stats.bootstrap((latency,), np.median, n_resamples=10_000, method="percentile", random_state=2026)
print("24: scipy bootstrap CI =", np.round([r.confidence_interval.low, r.confidence_interval.high], 2))
obs_diff = B.mean() - A.mean()
pooled_vals = np.concatenate([A, B])
count = 0
N = 10_000
for _ in range(N):
    perm = rng.permutation(pooled_vals)
    count += abs(perm[10:].mean() - perm[:10].mean()) >= abs(obs_diff) - 1e-12
print(f"24: permutation p = {count / N:.4f}  (obs diff {obs_diff:.2f})")
pr = stats.permutation_test((B, A), lambda x, y: x.mean() - y.mean(), n_resamples=10_000, random_state=2026)
print(f"24: scipy permutation p = {pr.pvalue:.4f}")
