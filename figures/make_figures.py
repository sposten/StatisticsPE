"""Generate every SVG figure in the Statistics guide.

Run from the repo root:
  uv run --no-project --with numpy --with scipy --with pandas --with statsmodels \
    --with matplotlib python figures/make_figures.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
from statsmodels.stats.proportion import proportions_ztest

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "code" / "data"
BLUE, RED, GREEN, INK, GRAY = "#2563eb", "#dc2626", "#16a34a", "#0f172a", "#94a3b8"
plt.rcParams.update({
    "svg.fonttype": "none", "font.size": 11, "axes.edgecolor": INK, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": "white", "axes.facecolor": "white", "legend.frameon": False,
})

def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / f"{name}.svg", format="svg")
    plt.close(fig)
    print("wrote", name)

# 1. Shape: skewed latencies, histogram + box plot
rng = np.random.default_rng(1)
lat = rng.lognormal(mean=np.log(110), sigma=0.45, size=500)
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.5, 4.2), sharex=True, gridspec_kw={"height_ratios": [3, 1]})
ax1.hist(lat, bins=40, color=BLUE, alpha=0.85, edgecolor="white")
ax1.axvline(np.median(lat), color=GREEN, lw=2, label=f"median {np.median(lat):.0f} ms")
ax1.axvline(lat.mean(), color=RED, lw=2, ls="--", label=f"mean {lat.mean():.0f} ms")
ax1.set_ylabel("requests"); ax1.legend()
ax2.boxplot(lat, orientation="horizontal", widths=0.6, patch_artist=True,
            boxprops=dict(facecolor="#dbeafe", edgecolor=INK), medianprops=dict(color=GREEN, lw=2),
            flierprops=dict(marker="o", markersize=3, markeredgecolor=RED))
ax2.set_yticks([]); ax2.set_xlabel("response time (ms)")
print("fig01 median, mean:", round(np.median(lat)), round(lat.mean()))
save(fig, "fig01_shape")

# 2. How charts lie: truncated axis
fig, axes = plt.subplots(1, 2, figsize=(6.5, 3.0))
labels, vals = ["Brand X", "Brand Y"], [41.2, 42.0]
axes[0].bar(labels, vals, color=[GRAY, RED]); axes[0].set_ylim(41, 42.1)
axes[0].set_ylabel("battery life (h)"); axes[0].set_title("Axis starts at 41", fontsize=11)
axes[1].bar(labels, vals, color=[GRAY, BLUE]); axes[1].set_ylim(0, 45)
axes[1].set_title("Axis starts at 0", fontsize=11)
save(fig, "fig02_axis_trick")

# 3. Distribution gallery
fig, ax = plt.subplots(2, 3, figsize=(6.5, 4.4))
k = np.arange(0, 7); ax[0, 0].bar(k, stats.binom.pmf(k, 20, 0.05), color=BLUE); ax[0, 0].set_title("Binomial(20, 0.05)", fontsize=10)
k = np.arange(0, 11); ax[0, 1].bar(k, stats.poisson.pmf(k, 3), color=BLUE); ax[0, 1].set_title("Poisson(3)", fontsize=10)
x = np.linspace(960, 1040, 300); ax[0, 2].plot(x, stats.norm.pdf(x, 1000, 10), color=BLUE, lw=2); ax[0, 2].set_title("Normal(1000, 10)", fontsize=10)
x = np.linspace(0, 8000, 300); ax[1, 0].plot(x, stats.expon.pdf(x, scale=2000), color=BLUE, lw=2); ax[1, 0].set_title("Exponential(mean 2000)", fontsize=10)
ax[1, 0].set_xticks([0, 4000, 8000])
x = np.linspace(-4, 4, 300); ax[1, 1].plot(x, stats.norm.pdf(x), color=GRAY, lw=2, label="normal")
ax[1, 1].plot(x, stats.t.pdf(x, 3), color=RED, lw=2, label="t, 3 df"); ax[1, 1].set_title("t vs normal", fontsize=10); ax[1, 1].legend(fontsize=8)
x = np.linspace(0.01, 15, 300)
for df_, c in ((1, BLUE), (4, GREEN), (8, RED)):
    ax[1, 2].plot(x, stats.chi2.pdf(x, df_), color=c, lw=2, label=f"{df_} df")
ax[1, 2].set_ylim(0, 0.5); ax[1, 2].set_title("Chi-square", fontsize=10); ax[1, 2].legend(fontsize=8)
for a in ax.ravel():
    a.set_yticks([]); a.tick_params(labelsize=8)
save(fig, "fig03_distributions")

# 4. CLT
rng = np.random.default_rng(42)
fig, ax = plt.subplots(1, 3, figsize=(6.5, 2.6), sharey=False)
for a, n in zip(ax, (1, 5, 30)):
    means = rng.exponential(2.0, size=(10_000, n)).mean(axis=1)
    a.hist(means, bins=50, density=True, color=BLUE, alpha=0.85, edgecolor="white")
    if n > 1:
        xx = np.linspace(means.min(), means.max(), 200)
        a.plot(xx, stats.norm.pdf(xx, 2, 2 / np.sqrt(n)), color=RED, lw=1.8)
    a.set_title(f"mean of {n}", fontsize=10); a.set_yticks([]); a.set_xlabel("wait (min)", fontsize=9)
save(fig, "fig04_clt")

# 5. CI coverage
rng = np.random.default_rng(5)
fig, ax = plt.subplots(figsize=(6.5, 3.6))
miss = 0
for i in range(50):
    x = rng.normal(10, 0.4, 12)
    lo, hi = stats.t.interval(0.95, 11, loc=x.mean(), scale=x.std(ddof=1) / np.sqrt(12))
    ok = lo <= 10 <= hi; miss += not ok
    ax.plot([i, i], [lo, hi], color=BLUE if ok else RED, lw=2)
    ax.plot(i, x.mean(), "o", color=INK, ms=2.5)
ax.axhline(10, color=INK, lw=1, ls="--")
ax.set_xlabel("repeat of the whole experiment"); ax.set_ylabel("battery life (h)")
print("fig05 misses:", miss)
save(fig, "fig05_ci_coverage")

# 6. Power picture
fig, ax = plt.subplots(figsize=(6.5, 3.0))
x = np.linspace(-4, 6.5, 500); shift = 2.5; crit = 1.96
ax.plot(x, stats.norm.pdf(x), color=INK, lw=2, label="if H0 is true")
ax.plot(x, stats.norm.pdf(x, shift), color=BLUE, lw=2, label="if the real effect exists")
ax.fill_between(x[x >= crit], stats.norm.pdf(x[x >= crit]), color=RED, alpha=0.5, label="alpha (false alarm)")
ax.fill_between(x[x <= -crit], stats.norm.pdf(x[x <= -crit]), color=RED, alpha=0.5)
ax.fill_between(x[x >= crit], stats.norm.pdf(x[x >= crit], shift), color=BLUE, alpha=0.2, label=f"power = {stats.norm.sf(crit - shift):.2f}")
ax.fill_between(x[x < crit], stats.norm.pdf(x[x < crit], shift), color=GRAY, alpha=0.3, label="beta (miss)")
ax.axvline(crit, color=RED, lw=1, ls="--")
ax.set_yticks([]); ax.set_xlabel("test statistic"); ax.legend(fontsize=8, loc="upper left")
save(fig, "fig06_power")

# 7. Simpson's paradox
fig, ax = plt.subplots(figsize=(6.5, 3.0))
groups = ["easy repairs", "hard repairs", "all repairs"]
A = [90 / 100, 140 / 200, 230 / 300]; B = [255 / 300, 39 / 60, 294 / 360]
xx = np.arange(3); w = 0.36
ba = ax.bar(xx - w / 2, A, w, color=BLUE, label="Method A")
bb = ax.bar(xx + w / 2, B, w, color=GRAY, label="Method B")
for bars in (ba, bb):
    for b_ in bars:
        ax.text(b_.get_x() + b_.get_width() / 2, b_.get_height() + 0.01, f"{b_.get_height():.0%}", ha="center", fontsize=9)
ax.set_xticks(xx, groups); ax.set_ylim(0, 1.05); ax.set_ylabel("success rate"); ax.legend(loc="upper right", ncols=2)
save(fig, "fig07_simpson")

# 8. Regression + residuals
temp = np.array([-10, -5, 0, 5, 10, 15, 20, 25, 30, 35])
run = np.array([7.1, 7.9, 8.4, 9.0, 9.6, 9.9, 10.3, 10.2, 10.6, 10.4])
fit = stats.linregress(temp, run)
fig, ax = plt.subplots(1, 2, figsize=(6.5, 2.9))
ax[0].plot(temp, run, "o", color=BLUE); tt = np.linspace(-12, 37, 10)
ax[0].plot(tt, fit.intercept + fit.slope * tt, color=RED, lw=2)
ax[0].set_xlabel("temperature (°C)"); ax[0].set_ylabel("runtime (h)")
res = run - (fit.intercept + fit.slope * temp)
ax[1].axhline(0, color=INK, lw=1); ax[1].plot(temp, res, "o", color=RED)
ax[1].set_xlabel("temperature (°C)"); ax[1].set_ylabel("residual (h)")
save(fig, "fig08_regression")

# 9. Beta-binomial
fig, ax = plt.subplots(figsize=(6.5, 3.0))
p = np.linspace(0, 1, 500)
ax.plot(p, stats.beta.pdf(p, 1, 1), color=GRAY, lw=2, ls="--", label="flat prior Beta(1,1)")
ax.plot(p, stats.beta.pdf(p, 19, 3), color=BLUE, lw=2, label="posterior Beta(19,3)")
ax.plot(p, stats.beta.pdf(p, 45, 5), color=GREEN, lw=1.5, ls="--", label="informed prior Beta(45,5)")
ax.plot(p, stats.beta.pdf(p, 63, 7), color=RED, lw=2, label="posterior Beta(63,7)")
ax.set_xlabel("pass rate p"); ax.set_yticks([]); ax.legend(fontsize=8, loc="upper left")
save(fig, "fig09_beta")

# 10. Control chart
sub = pd.read_csv(DATA / "control_chart.csv").to_numpy()
xbar = sub.mean(axis=1); center = xbar[:20].mean(); s = sub[:20].std(ddof=1) / np.sqrt(5)
ucl, lcl = center + 3 * s, center - 3 * s
fig, ax = plt.subplots(figsize=(6.5, 3.0))
idx = np.arange(1, 31)
ax.plot(idx, xbar, "-o", color=BLUE, ms=4)
out = (xbar > ucl) | (xbar < lcl)
ax.plot(idx[out], xbar[out], "o", color=RED, ms=7)
for y, lab in ((center, "center"), (ucl, "UCL"), (lcl, "LCL")):
    ax.axhline(y, color=INK if lab == "center" else RED, lw=1, ls="-" if lab == "center" else "--")
    ax.text(1.01, y, lab, transform=ax.get_yaxis_transform(), va="center", fontsize=9)
ax.axvline(22.5, color=GRAY, lw=1, ls=":")
ax.set_xlabel("subgroup (5 parts each)"); ax.set_ylabel("mean thickness (µm)")
save(fig, "fig10_control_chart")

# 11. Peeking: A/A p-value traces
rng = np.random.default_rng(11)
fig, ax = plt.subplots(figsize=(6.5, 3.0))
looks, step = 20, 1000
crossed = 0
for i in range(25):
    a = rng.uniform(size=looks * step) < 0.04; b = rng.uniform(size=looks * step) < 0.04
    ps = [proportions_ztest([a[:L * step].sum(), b[:L * step].sum()], [L * step, L * step])[1] for L in range(1, looks + 1)]
    hit = min(ps) < 0.05; crossed += hit
    ax.plot(range(1, looks + 1), ps, color=RED if hit else GRAY, lw=1.6 if hit else 1, alpha=0.9 if hit else 0.6)
ax.axhline(0.05, color=INK, ls="--", lw=1); ax.set_yscale("log"); ax.set_ylim(0.002, 1.05)
ax.set_xlabel("look (thousands of visitors per arm)"); ax.set_ylabel("p-value (log scale)")
print("fig11 traces crossing 0.05:", crossed, "of 25")
save(fig, "fig11_peeking")

# 12. Scenario: lockup rates with CIs
fleet = pd.read_csv(DATA / "fleet_clean.csv", dtype={"firmware": str})
def ci(k, e):
    lo = stats.chi2.ppf(0.025, 2 * k) / 2 if k > 0 else 0
    hi = stats.chi2.ppf(0.975, 2 * k + 2) / 2
    return 1000 * k / e, 1000 * lo / e, 1000 * hi / e
fig, ax = plt.subplots(figsize=(6.5, 3.0))
cats = [("all devices", fleet), ("rev B only", fleet[fleet.hw_rev == "B"]), ("rev C only", fleet[fleet.hw_rev == "C"])]
for j, (name, d) in enumerate(cats):
    for off, fw, col in ((-0.15, "3.1", GRAY), (0.15, "3.2", BLUE)):
        g = d[d.firmware == fw]
        r, lo, hi = ci(g.lockups.sum(), g.days_observed.sum())
        ax.errorbar(j + off, r, yerr=[[r - lo], [hi - r]], fmt="o", color=col, capsize=4, ms=7,
                    label=f"firmware {fw}" if j == 0 else None)
ax.set_xticks(range(3), [c[0] for c in cats]); ax.set_xlim(-0.6, 2.6)
ax.set_ylabel("lockups per 1,000 device-days"); ax.set_ylim(0, 5); ax.legend(loc="upper right")
save(fig, "fig12_scenario_rates")
