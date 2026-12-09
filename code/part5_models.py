"""Part 5 examples: relationships, regression, Bayes, reliability, A/B (sections 25-31)."""
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize, proportions_ztest

# 25/27: battery runtime vs temperature
temp = np.array([-10, -5, 0, 5, 10, 15, 20, 25, 30, 35])
runtime = np.array([7.1, 7.9, 8.4, 9.0, 9.6, 9.9, 10.3, 10.2, 10.6, 10.4])
r, pr = stats.pearsonr(temp, runtime)
rho, _ = stats.spearmanr(temp, runtime)
print(f"25: Pearson r = {r:.3f} (p={pr:.2g})  Spearman rho = {rho:.3f}")

# 26: Simpson's paradox, repair methods
data = {"A": {"easy": (90, 100), "hard": (140, 200)}, "B": {"easy": (255, 300), "hard": (39, 60)}}
for m, d in data.items():
    tot_ok = sum(v[0] for v in d.values()); tot = sum(v[1] for v in d.values())
    print(f"26: {m}: easy {d['easy'][0]/d['easy'][1]:.1%}  hard {d['hard'][0]/d['hard'][1]:.1%}  overall {tot_ok}/{tot} = {tot_ok/tot:.1%}")

# 27: simple linear regression
fit = stats.linregress(temp, runtime)
print(f"27: slope={fit.slope:.4f} h/degC  intercept={fit.intercept:.3f}  R^2={fit.rvalue**2:.3f}  slope SE={fit.stderr:.4f}")
pred = fit.intercept + fit.slope * temp
resid = runtime - pred
print("27: residuals =", np.round(resid, 2))
print("27: predict at 12 C =", round(fit.intercept + fit.slope * 12, 2), " at 60 C =", round(fit.intercept + fit.slope * 60, 2))
df = pd.DataFrame({"temp": temp, "runtime": runtime})
q = smf.ols("runtime ~ temp + I(temp**2)", data=df).fit()
print(f"27: quadratic R^2 = {q.rsquared:.3f}")
print("27: polyfit slope, intercept =", np.round(np.polyfit(temp, runtime, 1), 4))

# 28: multiple regression and logistic regression (simulated, fixed seed)
rng = np.random.default_rng(28)
n = 200
d = pd.DataFrame({"temp": rng.uniform(-10, 35, n), "brightness": rng.integers(1, 6, n)})
d["runtime"] = 9.0 + 0.06 * d.temp - 0.45 * d.brightness + rng.normal(0, 0.4, n)
mfit = smf.ols("runtime ~ temp + brightness", data=d).fit()
print("28: OLS coefficients:\n", mfit.params.round(3).to_string())
print("28: 95% CI:\n", mfit.conf_int().round(3).to_string())
print(f"28: R^2 = {mfit.rsquared:.3f}  adj R^2 = {mfit.rsquared_adj:.3f}")
d["temp_hot"] = rng.uniform(20, 70, n)
logit_p = -9.0 + 0.15 * d.temp_hot
d["failed"] = (rng.uniform(size=n) < 1 / (1 + np.exp(-logit_p))).astype(int)
lfit = smf.logit("failed ~ temp_hot", data=d).fit(disp=0)
print("28: logit coefs:", lfit.params.round(4).to_dict())
print(f"28: odds ratio per +1 C = {np.exp(lfit.params['temp_hot']):.3f}  per +10 C = {np.exp(10*lfit.params['temp_hot']):.2f}")
for t in (40, 60):
    print(f"28: P(fail) at {t} C =", round(float(lfit.predict(pd.DataFrame({'temp_hot': [t]}))[0]), 3))
print("28: failures observed =", d.failed.sum(), "of", n)

# 29: beta-binomial
k, nb = 18, 20
for a, b, name in [(1, 1, "flat Beta(1,1)"), (45, 5, "informed Beta(45,5)")]:
    post = stats.beta(a + k, b + nb - k)
    lo, hi = post.ppf([0.025, 0.975])
    print(f"29: {name}: posterior Beta({a+k},{b+nb-k}) mean={post.mean():.3f} 95% CrI=({lo:.3f},{hi:.3f}) P(p>0.85)={post.sf(0.85):.3f}")
print("29: frequentist 18/20 =", k / nb, " Wilson-free exact CI:", np.round(stats.binomtest(k, nb).proportion_ci(), 3))

# 30: reliability and measurement
T, rf = 12_000, 5
mtbf = T / rf
lo = 2 * T / stats.chi2.ppf(0.95, 2 * rf + 2)
hi = 2 * T / stats.chi2.ppf(0.05, 2 * rf)
print(f"30: MTBF={mtbf:.0f} h  90% CI=({lo:.0f}, {hi:.0f}) h")
print(f"30: P(survive 1000 h) at MTBF 2400 = {np.exp(-1000/2400):.3f};  P(survive to MTBF) = {np.exp(-1):.3f}")
v = np.array([5.012, 5.008, 5.015, 5.010, 5.011])
print(f"30: mean={v.mean():.4f} sd={v.std(ddof=1):.4f} se={v.std(ddof=1)/np.sqrt(v.size):.4f} bias vs 5.000={v.mean()-5:.4f}")
rng = np.random.default_rng(30)
sub = rng.normal(100.0, 2.0, (30, 5))
sub[22:] += 3.0
xbar = sub.mean(axis=1)
center = xbar[:20].mean()
sigma_xbar = sub[:20].std(ddof=1) / np.sqrt(5)
ucl, lcl = center + 3 * sigma_xbar, center - 3 * sigma_xbar
print(f"30: center={center:.2f} UCL={ucl:.2f} LCL={lcl:.2f}  out-of-control points:", [i + 1 for i, x in enumerate(xbar) if x > ucl or x < lcl])
# save for the figure
pd.DataFrame(sub, columns=[f"m{i}" for i in range(1, 6)]).to_csv("data/control_chart.csv", index=False)

# 31: A/B testing
es = proportion_effectsize(0.046, 0.040)
nn = NormalIndPower().solve_power(effect_size=es, alpha=0.05, power=0.8)
print(f"31: n per arm for 4.0% -> 4.6% = {np.ceil(nn):.0f}")
es2 = proportion_effectsize(0.044, 0.040)
print(f"31: n per arm for 4.0% -> 4.4% = {np.ceil(NormalIndPower().solve_power(effect_size=es2, alpha=0.05, power=0.8)):.0f}")
print(f"31: P(>=1 false positive in 20 metrics) = {1 - 0.95**20:.3f}; Bonferroni alpha = {0.05/20}")
# peeking simulation: A/A test, 20 looks
rng = np.random.default_rng(31)
sims, looks, step, p0 = 2000, 20, 1000, 0.04
peek_fp = 0
final_fp = 0
for _ in range(sims):
    a = rng.uniform(size=looks * step) < p0
    b = rng.uniform(size=looks * step) < p0
    stopped = False
    for L in range(1, looks + 1):
        m = L * step
        _, pv = proportions_ztest([a[:m].sum(), b[:m].sum()], [m, m])
        if pv < 0.05 and not stopped:
            stopped = True
    peek_fp += stopped
    final_fp += pv < 0.05
print(f"31: A/A false positive rate: peeking 20 times = {peek_fp/sims:.3f}, single final look = {final_fp/sims:.3f}")
