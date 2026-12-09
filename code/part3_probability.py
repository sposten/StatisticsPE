"""Part 3 examples: probability (sections 11-17)."""
import numpy as np
from scipy import stats
from fractions import Fraction as F
from itertools import product

# 11: two dice
rolls = list(product(range(1, 7), repeat=2))
print("P(sum=7) =", F(sum(a + b == 7 for a, b in rolls), 36))
print("P(at least one six) =", F(sum(6 in r for r in rolls), 36))
print("P(no six in 4 rolls) =", round((5/6)**4, 4), " P(at least one) =", round(1 - (5/6)**4, 4))

# 12: defects by shift table
#            defective  ok
table = {"day": (12, 588), "night": (18, 382)}
tot = sum(a + b for a, b in table.values())
defects = sum(a for a, _ in table.values())
print("P(defect) =", round(defects / tot, 4))
print("P(defect | night) =", round(18 / 400, 4), " P(defect | day) =", round(12 / 600, 4))
print("P(night | defect) =", round(18 / 30, 4))

# 13: Bayes, medical test
prev, sens, spec = 0.01, 0.95, 0.95
ppv = sens * prev / (sens * prev + (1 - spec) * (1 - prev))
print("PPV =", round(ppv, 4))
print("per 10,000: sick", 10000 * prev, "true+", 10000 * prev * sens,
      "false+", 10000 * (1 - prev) * (1 - spec))
# second positive test, independent
prior2 = ppv
ppv2 = sens * prior2 / (sens * prior2 + (1 - spec) * (1 - prior2))
print("PPV after two positives =", round(ppv2, 4))
# spam
p_spam, p_w_spam, p_w_ham = 0.4, 0.20, 0.01
post = p_w_spam * p_spam / (p_w_spam * p_spam + p_w_ham * (1 - p_spam))
print("P(spam | 'winner') =", round(post, 4))

# 14: expectation and variance of a die; a warranty bet
x = np.arange(1, 7)
print("E[die] =", x.mean(), " Var =", F(35, 12), "=", round(x.var(), 4), " SD =", round(x.std(), 4))
# warranty: costs 30 to buy; 8% chance of a 250 repair
ev_cost = 0.08 * 250
print("expected repair cost =", ev_cost)

# 15: binomial and Poisson
b = stats.binom(20, 0.05)
print("binom P(0) =", round(b.pmf(0), 4), " P(>=2) =", round(b.sf(1), 4),
      " mean =", b.mean(), " sd =", round(b.std(), 4))
p = stats.poisson(3)
print("poisson P(0) =", round(p.pmf(0), 4), " P(>=6) =", round(p.sf(5), 4))
print("poisson(8h*3) P(<=15) =", round(stats.poisson(24).cdf(15), 4))

# 16: normal and exponential
n = stats.norm(1000, 10)
print("P(outside 980..1020) =", round(1 - (n.cdf(1020) - n.cdf(980)), 4))
print("P(>1025) =", round(n.sf(1025), 5))
e = stats.expon(scale=2000)
print("P(survive 1000 h) =", round(e.sf(1000), 4), " median life =", round(e.median(), 1))
print("P(survive 3000|survived 2000) =", round(e.sf(3000) / e.sf(2000), 4), "= P(survive 1000)")
print("z 1.96 two-sided =", round(2 * stats.norm.sf(1.96), 4))

# 17: LLN and CLT simulation
rng = np.random.default_rng(42)
flips = rng.integers(0, 2, 100_000)
for k in (10, 100, 1000, 100_000):
    print(f"heads fraction after {k}:", flips[:k].mean())
waits = rng.exponential(scale=2.0, size=(10_000, 30))
means = waits.mean(axis=1)
print("CLT: mean of means =", round(means.mean(), 3), " sd of means =", round(means.std(ddof=1), 3),
      " theory 2/sqrt(30) =", round(2 / np.sqrt(30), 3))
print("skew raw =", round(stats.skew(waits.ravel()), 2), " skew of means =", round(stats.skew(means), 2))
