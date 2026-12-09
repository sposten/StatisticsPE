import numpy as np
from scipy import stats

rng = np.random.default_rng(42)            # fixed seed = same numbers every run
rolls = rng.integers(1, 7, size=600)       # 600 rolls of a fair die
print("sixes:", (rolls == 6).sum(), "expected:", 600 / 6)
print("mean roll:", rolls.mean())
print(stats.binomtest((rolls == 6).sum(), 600, 1/6))
