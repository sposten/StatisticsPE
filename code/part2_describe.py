"""Part 2 examples: describing data (sections 6-9)."""
import numpy as np
import pandas as pd
from scipy import stats

# API response times in milliseconds (one slow request at the end)
latency = np.array([112, 98, 105, 120, 101, 97, 130, 108, 99, 104, 115, 960])

print("n =", latency.size)
print("mean   =", round(latency.mean(), 1))
print("median =", np.median(latency))
print("trimmed mean (10% each end) =", round(stats.trim_mean(latency, 0.1), 1))
no_out = latency[latency < 500]
print("mean without 960 =", round(no_out.mean(), 1), " median =", np.median(no_out))

print("range =", latency.max() - latency.min())
print("sample SD (ddof=1) =", round(latency.std(ddof=1), 1))
print("population SD (ddof=0) =", round(latency.std(ddof=0), 1))
q1, q3 = np.percentile(latency, [25, 75])
print("Q1, Q3 =", q1, q3, " IQR =", q3 - q1)
print("Tukey fences =", q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1))
print("MAD (scaled) =", round(stats.median_abs_deviation(latency, scale="normal"), 1))
print("SD without 960 =", round(no_out.std(ddof=1), 1))
print("skewness =", round(stats.skew(latency), 2))
print("p90, p99 =", np.percentile(latency, [90, 99]).round(1))

s = pd.Series(latency, name="ms")
print(s.describe().round(1))

# z-scores: comparing two exam scores
print("z physics =", round((82 - 70) / 8, 2), " z chem =", round((75 - 60) / 10, 2))
