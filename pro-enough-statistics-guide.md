# The "Pro Enough" Guide to Statistics & Probability

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Welcome! If you're a student or an early-career engineer, statistics probably reached you as a semester of formulas with Greek letters, a table of z-scores at the back of the book, and a nagging feeling that you could pass the exam without ever knowing what a p-value actually *is*. Meanwhile, your job keeps asking statistical questions: Did the fix work? Is the new page better? How many units do we need to test? Is that spike real or just noise? This guide is here to close that gap.

Statistics is the craft of learning from data when the data is noisy, incomplete and collected by imperfect people (us). Probability is the language underneath it: a precise way to talk about "how surprised should I be?" Together they let you put an honest number on uncertainty instead of pretending it isn't there. Every engineer, scientist, product manager and voter makes better calls with them, and gets fooled less by people who use them badly.

You don't need to be a statistician to use them well. You need to be **Pro Enough**: able to describe a dataset honestly, reason about chance without tripping over base rates, pick a sensible test, read a confidence interval correctly, fit and question a regression, design a fair A/B test, and, most important of all, notice when a number doesn't make sense. We'll lean on the computer for the arithmetic (Python, with spreadsheet formulas alongside) so your energy goes into the part a computer can't do: asking the right question and judging the answer.

The layout follows how you'll actually learn it. **Part 1** covers why statistics exists, sets up your tools, and looks at where data comes from, because most statistical disasters happen before anyone computes anything. **Part 2** describes data: centers, spreads, shapes, and charts that tell the truth. **Part 3** is probability: the rules, Bayes' theorem, random variables, the distributions that keep showing up, and the central limit theorem. **Part 4** is inference: standard errors, confidence intervals, hypothesis tests, power, the common tests, and the computer-age shortcuts of bootstrapping and permutation. **Part 5** covers relationships and models: correlation, confounding, Simpson's paradox, regression, Bayesian thinking, reliability and measurement, and A/B testing. **Part 6** is one running project, **"Did the Firmware Fix It?"**: a small hardware team asks whether a firmware update really cut device lockups (and their web teammate runs a sign-up page A/B test on the side). You'll clean the data, estimate rates, test, find a confounder, fit a model, and write a one-page conclusion that says what the data can and can't tell you. Part 6 ends with how to read a study critically and the "My numbers don't make sense, now what?" playbook. The appendices are a cheat sheet, a glossary, a reading list, and answers to every exercise.

**Prerequisites:** high-school algebra. A little calculus helps for the continuous distributions (*The "Pro Enough" Guide to Calculus* covers densities and areas under curves), but you can follow every section without it.

*Last updated: December 2026. The mathematics doesn't change, but Python library versions, function names and defaults do (pandas and SciPy both move steadily), so check install commands and function signatures against the current documentation.*

---

## Part 1: Foundations: Questions, Tools and Where Data Comes From

### 1. Why Statistics? (And the 90-Second History Lesson)

#### Why You'll Actually Use It

Here's an honest list of statistical questions from an ordinary engineering month:

- **"Did the fix work?"** Crash reports dropped from 41 last week to 29 this week. Is that the fix, or just a quiet week?
- **"How many do we need to test?"** QA wants to sign off a battery spec. Is 12 units enough? Is 100?
- **"Is the new version faster?"** Median page load went from 212 ms to 205 ms. Real, or noise?
- **"Which design converts better?"** Marketing wants to ship the green button because it "won" after two days.
- **"When will it break?"** A supplier quotes an MTBF of 50,000 hours. What does that number promise, and what doesn't it?
- **"Is the sensor drifting?"** Readings crept up 0.3% over a month. Recalibrate, or ignore?
- **"Should I believe this headline?"** A study says people who drink coffee live longer. Should you drink more coffee?

None of these is answered by a formula alone. Each needs three things: a clear question, data collected in a way that can answer it, and a way to tell signal from noise. Statistics is the toolkit for the third thing and a set of hard-won warnings about the first two.

There's also a citizen's reason. News, ads, politics and your group chat are full of percentages, risks and charts. A little statistical literacy is armor: you'll spot the truncated axis, the missing denominator, the relative risk with no absolute risk, and the correlation dressed up as a cause. *The "Pro Enough" Guide to Logical Fallacies & Debate Strategies* covers the rhetorical side of misleading numbers; this guide covers the math.

#### Probability vs. Statistics

The two words get used together, but they run in opposite directions:

- **Probability** starts from a known process and asks what data it will produce. "A fair die is rolled 60 times. How many sixes should I expect, and how much will that vary?"
- **Statistics** starts from data and asks what process produced it. "I rolled this die 60 times and got 19 sixes. Is it fair?"

Probability is deduction; statistics is inference. You need the first to do the second, which is why Part 3 comes before Part 4.

#### The 90-Second Origin Story

- **1654:** Blaise Pascal and Pierre de Fermat trade letters about how to split the pot in an interrupted gambling game. Modern probability is born from a dice problem.
- **1733:** Abraham de Moivre shows that the binomial distribution, for many trials, is approximated by a bell-shaped curve: the first appearance of what we now call the normal distribution.
- **1763:** Thomas Bayes's essay on reasoning backward from evidence to causes is published after his death by his friend Richard Price. Pierre-Simon Laplace develops the idea far further over the following decades.
- **1805–1809:** Adrien-Marie Legendre publishes the method of least squares; Carl Friedrich Gauss connects it to the normal distribution of errors. Astronomers use it to fit orbits.
- **1880s–1900:** Francis Galton describes regression toward the mean; Karl Pearson develops correlation and the chi-square test.
- **1908:** William Sealy Gosset, a brewer at Guinness who had to publish under the pen name "Student," works out the t-distribution for small samples. Beer quality control gave us the t-test.
- **1924–1935:** Walter Shewhart sketches the first control chart in a 1924 memo while working on telephone equipment quality; Ronald Fisher's books (1925, 1935) popularize p-values, analysis of variance and randomized experiments; Jerzy Neyman and Egon Pearson formalize hypothesis testing with two kinds of error.
- **1979:** Bradley Efron introduces the bootstrap. Cheap computing starts replacing tables of formulas with simulation.
- **1990s–today:** Fast computers make Bayesian methods practical; the web makes A/B testing routine; and a "replication crisis" in several sciences forces a hard look at how p-values get used (Section 39).

> [!NOTE]
> **The Pro Enough promise for this guide.** Every number in every worked example and every answer in Appendix D was produced by running the scripts in the repository's `code/` folder. If you change the data, rerun the script; don't trust a number you can't regenerate.

> **Try It Yourself (3 mins):** Pick one claim with a number in it from today's news or your work chat. Write down (a) the question it is answering, (b) who or what was measured, and (c) what it's being compared to. If you can't fill in (c), that's already the most common statistical problem there is.

### 2. Setting Up Your Statistics Lab

#### The Tools and What Each Is For

You'll use a small, free stack that working analysts actually use:

| Tool | What it does here | Why this one |
| :--- | :--- | :--- |
| **Python 3** | The language that glues it all together | Free, everywhere, readable |
| **uv** | Installs Python packages and runs scripts in a throwaway environment | One fast tool, no environment juggling |
| **NumPy** | Arrays, random numbers, basic math | The foundation of numeric Python |
| **SciPy** (`scipy.stats`) | Distributions, tests, bootstrap, permutation tests | One import covers most of this guide |
| **pandas** | Tables (DataFrames): load CSVs, group, summarize | The standard for tabular data |
| **statsmodels** | Regression, power analysis, proportion tests | Statistician-style output with CIs and p-values |
| **matplotlib** | Plots | Every plot in this guide was drawn with it |
| **A spreadsheet** | Quick looks and sharing with non-coders | Excel, Google Sheets and LibreOffice Calc share the key functions |
| **Jupyter** (optional) | Notebook: code, output and notes together | Great for exploring; scripts are better for anything you'll rerun |

If you're new to the terminal, *The "Pro Enough" New User's Guide to Linux* gets you comfortable, and *The "Pro Enough" Guide to Python* covers the language properly. You only need enough Python here to run and tweak short scripts.

#### One Command to Get Going

Install `uv` once (see its documentation at docs.astral.sh/uv for your platform), then run any script with the whole stack, no virtual environment to set up or activate:

```bash
uv run --no-project --with numpy --with scipy --with pandas \
  --with statsmodels --with matplotlib python my_script.py
```

The first run downloads the packages (a minute or so); later runs start almost instantly from uv's cache. For interactive exploration, add `--with jupyterlab` and run `jupyter lab` instead of `python my_script.py`.

> [!TIP]
> **Tired of typing it?** Put the long command in a shell alias, e.g. `alias statpy='uv run --no-project --with numpy --with scipy --with pandas --with statsmodels --with matplotlib python'`, then just run `statpy my_script.py`. *The "Pro Enough" Guide to Bash Scripting* shows how to make aliases permanent.

#### Your First Statistical Check

Save this as `first.py` and run it:

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(42)            # fixed seed = same numbers every run
rolls = rng.integers(1, 7, size=600)       # 600 rolls of a fair die
print("sixes:", (rolls == 6).sum(), "expected:", 600 / 6)
print("mean roll:", rolls.mean())
print(stats.binomtest((rolls == 6).sum(), 600, 1/6))
```

You'll see a count of sixes near 100, a mean near 3.5, and a test result with a p-value. Don't worry about what the test means yet; by Section 20 you'll be able to explain every number it prints. The important habit is already in line 4: **a fixed random seed**. Anything you simulate should be reproducible, so a colleague (or you next month) gets the same answer.

#### The Spreadsheet Column

Spreadsheets are where most of the world's data analysis actually happens, so this guide puts the equivalent spreadsheet formula beside each key Python call. The names below work in Excel, Google Sheets and LibreOffice Calc:

| Job | Spreadsheet | Python |
| :--- | :--- | :--- |
| Mean | `=AVERAGE(A2:A13)` | `np.mean(x)` |
| Median | `=MEDIAN(A2:A13)` | `np.median(x)` |
| Sample standard deviation | `=STDEV.S(A2:A13)` | `np.std(x, ddof=1)` |
| Normal probability | `=NORM.DIST(x, mean, sd, TRUE)` | `stats.norm.cdf(x, mean, sd)` |
| t-test p-value | `=T.TEST(A2:A11, B2:B11, 2, 3)` | `stats.ttest_ind(a, b, equal_var=False)` |

*The "Pro Enough" Guide to Spreadsheets* goes much deeper on the spreadsheet side. For quick graphs of a function, Desmos and GeoGebra are free in a browser; for checking a formula, Wolfram Alpha is handy.

> **Try It Yourself (5 mins):** Install `uv`, save and run `first.py`, then change the seed from 42 to 7 and run it again. Which numbers changed, and which stayed exactly the same between two runs with the *same* seed?

### 3. What Kind of Data Is This?

#### Why It Matters

The type of a variable decides which summaries, charts and tests make sense. Average a column of ZIP codes and you'll get a number; it will just be meaningless. Half the "my numbers don't make sense" moments in Section 40 start with treating one kind of data as another.

#### The Main Types

| Type | What it is | Examples | Sensible summaries |
| :--- | :--- | :--- | :--- |
| **Categorical (nominal)** | Labels with no order | hardware revision, browser, country, pass/fail | counts, proportions, mode |
| **Ordinal** | Labels with an order but uneven gaps | survey 1–5 stars, T-shirt size, severity low/med/high | counts, median, percentiles |
| **Discrete numeric** | Counts | crashes per day, defects per board, users | mean, median, SD, rates |
| **Continuous numeric** | Measurements on a scale | voltage, latency, temperature, weight | mean, median, SD, percentiles |

Two finer distinctions show up in practice:

- **Interval vs. ratio.** Temperature in °C is *interval*: differences mean something (10 °C warmer), but ratios don't (20 °C isn't "twice as hot" as 10 °C, because zero is arbitrary). Mass, length and time are *ratio*: zero means none, so "twice as heavy" is meaningful. Kelvin is ratio.
- **Binary** variables (0/1, yes/no) are categorical, but coding them as 0 and 1 is a superpower: the mean of a 0/1 column *is* the proportion of ones. You'll use that trick constantly.

#### Things That Look Like Numbers But Aren't

- **IDs, ZIP codes, phone numbers, part numbers.** Store them as text. A spreadsheet that strips the leading zero from ZIP code 02134 has damaged your data.
- **Version numbers.** Firmware "3.10" is newer than "3.9", but as decimals 3.10 < 3.9. In Part 6, pandas will helpfully read firmware `3.1` and `3.2` as floating-point numbers unless you tell it otherwise.
- **Codes for categories.** If region is coded 1 = north, 2 = central, 3 = south, the "average region" of 1.9 is nonsense.

#### Tidy Data

Analysts organize tables in a shape often called **tidy**: one row per observation, one column per variable, one table per kind of thing. A tidy table of device telemetry has a row per device and columns like `device_id`, `hw_rev`, `firmware`, `days_observed` and `lockups`. Tools like pandas, spreadsheets' pivot tables and SQL all assume this shape. (*The "Pro Enough" Guide to Creating & Managing Databases* covers the same idea for SQL.)

In pandas, check what you've actually loaded before anything else:

```python
import pandas as pd
df = pd.read_csv("fleet.csv", dtype={"firmware": str, "device_id": str})
print(df.dtypes)     # what type pandas thinks each column is
print(df.head())     # the first five rows
```

> **Try It Yourself (3 mins):** Classify each variable as nominal, ordinal, discrete or continuous: (a) battery voltage, (b) number of support tickets per day, (c) customer satisfaction on a 1–5 scale, (d) the operating system a visitor uses, (e) time to first failure in hours, (f) a product's SKU code.

### 4. Populations, Samples and Where Data Comes From

#### Why It Matters

Statistics lets you learn about a big group by looking at a small part of it. That only works if the small part looks like the big group. If your sample is skewed, no formula fixes it: a precise answer to the wrong question is still wrong.

#### The Vocabulary

- **Population:** everyone or everything you want to draw a conclusion about. All units shipped this year; all visitors to the site; all adults in a country.
- **Sample:** the part you actually measured.
- **Parameter:** a number describing the population (the true average battery life of every unit built). Usually unknown, written with Greek letters: $\mu$ (mean), $\sigma$ (standard deviation), $p$ (proportion).
- **Statistic:** a number computed from the sample (the average of the 12 units you tested), written with Latin letters: $\bar x$, $s$, $\hat p$. A statistic is your *estimate* of a parameter.

#### Sampling Methods

| Method | How | When it's good |
| :--- | :--- | :--- |
| **Simple random sample** | Every member equally likely to be picked | The gold standard; easy when you have a list (all serial numbers) |
| **Stratified** | Split into groups (strata), sample randomly within each | Guarantees small groups are represented (e.g., each factory) |
| **Cluster** | Randomly pick whole groups, measure everyone in them | When going to a location is the expensive part (a few stores, all customers) |
| **Systematic** | Every $k$-th item off the line | Easy on a production line, risky if there's a periodic pattern |
| **Convenience** | Whoever's handy | Fast and cheap, and often badly biased |

In code, a simple random sample of 50 serial numbers from a list is one line: `rng.choice(serials, size=50, replace=False)`.

#### Bias: When the Sample Is Systematically Wrong

**Bias** is error that doesn't shrink when you collect more data. A big biased sample is just confidently wrong. The usual suspects:

- **Selection bias:** the way you picked units favors some kinds. Testing batteries only from the first hour of the shift, when the line is freshly calibrated.
- **Nonresponse bias:** the people who answer differ from those who don't. Satisfaction surveys over-hear from the delighted and the furious.
- **Survivorship bias:** you only see what made it through a filter. The often-retold story is about WWII bombers: statistician Abraham Wald's group pointed out that bullet holes on planes that *returned* show where a plane can be hit and survive; the armor belongs where the returning planes *weren't* hit. In engineering: analyzing only devices that phone home misses the ones that died.
- **Measurement bias:** the instrument or question nudges answers one way. A miscalibrated scale; a survey question that begins "Don't you agree that...".
- **Voluntary response:** online polls and app-store reviews, where people choose themselves.

The classic cautionary tale is the 1936 US presidential election. The *Literary Digest* mailed millions of straw-poll ballots, largely to people found through lists such as telephone directories and car registrations, got more than two million back, and predicted a comfortable win for Alf Landon. Franklin Roosevelt won in a landslide. Pollsters like George Gallup, with far smaller but better-chosen samples, called it correctly. Size didn't save a biased sample.

> [!IMPORTANT]
> **Random error shrinks with more data; bias doesn't.** Collecting ten times as much data from the same flawed process gives you a narrower interval around the wrong answer. Fix the collection before you scale it.

#### Sampling Error: The Honest Kind of Wrong

Even a perfect random sample won't match the population exactly. Draw a different random 12 batteries and you'll get a slightly different average. That wobble is **sampling error**, and unlike bias, it's predictable: it shrinks roughly as $1/\sqrt{n}$ (Section 18). Most of Part 4 is about quantifying it.

> **Try It Yourself (4 mins):** For each, name the likely bias: (a) a fitness app reports that its users exercise 40% more than average; (b) a company surveys customers by email about whether its emails are too frequent; (c) a study of failed startups uses only founders who agreed to be interviewed; (d) reliability is estimated from devices still reporting telemetry after a year.

### 5. Experiments vs. Observational Studies

#### Why It Matters

This is the single most important distinction in applied statistics. It decides whether you can say "X *causes* Y" or only "X and Y go together."

- In an **observational study**, you watch what happens without assigning anything. People chose to drink coffee; devices happened to get the update; users picked the dark theme.
- In an **experiment**, you assign the treatment. You decide which devices get the new firmware, which visitors see the new page, which patients get the drug.

#### Why Assignment Matters: Confounders

A **confounder** is a third variable that affects both the "treatment" and the outcome, so it creates an association that isn't causation. Coffee drinkers in an observational study might also differ in income, smoking and health at baseline. Devices that got a firmware update first might be the newer hardware (that exact problem drives Part 6).

```mermaid
flowchart LR
    C["Confounder (e.g. newer hardware)"] --> T["Treatment (got firmware 3.2)"]
    C --> Y["Outcome (fewer lockups)"]
    T -. "effect we want to measure" .-> Y
```

*Figure 1. A confounder opens a back door: it pushes both the treatment and the outcome, so the two move together even if the treatment does nothing.*

#### Randomization: The Great Equalizer

If *you* flip a coin to decide who gets the treatment, then on average the groups match on everything: age, hardware, climate, mood, and every variable you never thought to measure. Any difference in outcome that's bigger than chance can then be credited to the treatment. That's why the randomized controlled trial is the gold standard, and why an online A/B test (a randomized experiment on visitors) is so much more convincing than "we launched it and the numbers went up."

The ingredients of a good experiment:

1. **Control group:** a comparison that doesn't get the treatment (or gets the old version).
2. **Random assignment:** chance, not judgment, decides who gets what.
3. **Replication:** enough units that chance differences average out.
4. **Blinding** where possible: the people measuring (and in medicine, the patients) don't know who got what, so expectations can't leak into the results.
5. **A plan written down first:** what you'll measure, how many, and how you'll decide (Section 39 explains why).

```mermaid
flowchart TD
    Q["Did we assign the treatment?"] -->|No| O["Observational study"]
    Q -->|Yes| R["Was assignment random?"]
    R -->|No| N["Non-random experiment: confounding risk"]
    R -->|Yes| E["Randomized experiment"]
    O --> OC["Association only: adjust for known confounders, stay humble"]
    N --> OC
    E --> EC["Causal claim is reasonable (within the population studied)"]
```

*Figure 2. What you're allowed to conclude depends on how the data was made.*

#### When You Can't Experiment

Often you can't randomize: you can't assign people to smoke, or randomly break half your customers' devices. Observational data is still valuable. You adjust for known confounders (stratifying or regression, Sections 26–28), look for natural experiments, check that the association is strong, consistent and has a plausible mechanism, and phrase conclusions carefully: "devices on 3.2 had fewer lockups, *after accounting for hardware revision and temperature*" rather than "3.2 cuts lockups by 25%."

> [!TIP]
> **Engineers can usually randomize, so do.** If you control the rollout, roll out to a random subset rather than "the devices that were easiest to update." One line of code at rollout time saves weeks of arguing about confounders later.

> **Try It Yourself (4 mins):** Is each an experiment or an observational study, and what's one possible confounder for the observational ones? (a) You compare crash rates of users who turned on the beta features vs. those who didn't. (b) You randomly assign 50% of new servers to a new kernel and compare uptime. (c) A survey finds people who use standing desks report less back pain. (d) You flash new firmware onto 200 randomly chosen test units and compare battery drain to 200 untouched units.

## Part 2: Describing Data

Before you test anything, look at it. This part is about summarizing a pile of numbers honestly: where it sits, how spread out it is, what shape it has, and how to draw it without lying. All the examples use one small, realistic dataset: twelve API response times in milliseconds from a service you're on call for.

```python
import numpy as np
latency = np.array([112, 98, 105, 120, 101, 97, 130, 108, 99, 104, 115, 960])
```

Eleven requests were ordinary. One took nearly a second. Watch what that single number does to each summary.

### 6. Center: Mean, Median and Mode

#### Why It Matters

"What's a typical value?" is the first question anyone asks of data, and there are several honest answers that can differ a lot. Picking the wrong one is how a report ends up saying "average response time: 179 ms" for a service where almost every request takes about 105.

#### The Three Classic Centers

- **Mean** (average): add them up, divide by how many.
$$\bar x = \frac{1}{n}\sum_{i=1}^{n} x_i$$
In words: share the total out equally. It uses every value, which is its strength and its weakness.
- **Median:** sort the values and take the middle one (or the average of the two middle ones when $n$ is even). Half the data is below it, half above.
- **Mode:** the most common value. Mostly useful for categorical data ("the most common browser is...").

```python
from scipy import stats
print("mean   =", round(latency.mean(), 1))
print("median =", np.median(latency))
print("trimmed mean (10% each end) =", round(stats.trim_mean(latency, 0.1), 1))
```

```text
mean   = 179.1
median = 106.5
trimmed mean (10% each end) = 109.2
```

Remove the 960 ms request and the mean drops to 108.1 while the median barely moves (105.0). That's the core lesson: **the mean is sensitive to outliers; the median is robust.** A single slow request dragged the mean up by 70 ms, and the mean now describes no request that actually happened.

The **trimmed mean** is a compromise: drop a fixed fraction from each end, then average. Here it drops the fastest and the slowest request.

| Job | Spreadsheet | Python |
| :--- | :--- | :--- |
| Mean | `=AVERAGE(A2:A13)` | `np.mean(x)` |
| Median | `=MEDIAN(A2:A13)` | `np.median(x)` |
| Trimmed mean | `=TRIMMEAN(A2:A13, 0.2)` (0.2 = 20% total, split between the ends) | `stats.trim_mean(x, 0.1)` (fraction per end) |
| Mode | `=MODE.SNGL(A2:A13)` | `stats.mode(x)` or `pd.Series(x).mode()` |

#### Which One Should You Report?

- **Symmetric data without wild values** (manufacturing tolerances, repeated measurements): mean and median agree; report the mean.
- **Skewed data** (incomes, house prices, latencies, file sizes, time to failure): report the median, and often a high percentile too (Section 9).
- **When totals matter**, the mean is the right tool even for skewed data. If you're budgeting server cost per request, the slow requests really do cost more, and mean × count = total.

> [!TIP]
> **Report both when they disagree.** "Median 106 ms, mean 179 ms" tells a reader instantly that something has a long tail. Either number alone hides it.

#### Weighted Means

When values represent groups of different sizes, weight them. If one region has 1,000 devices with a 2% failure rate and another has 100 devices at 10%, the overall rate is not the average of 2% and 10% (6%); it's $(0.02 \times 1000 + 0.10 \times 100)/1100 = 2.7\%$. Averaging percentages from groups of different sizes is one of the most common mistakes in reports (Section 40). In a spreadsheet: `=SUMPRODUCT(rates, counts)/SUM(counts)`.

> **Try It Yourself (3 mins):** Seven boards draw these currents in mA: 42, 40, 41, 43, 40, 95, 41. Compute the mean and median by hand, then check with Python or a spreadsheet. Which would you put in a report about a "typical" board, and what would you say about the 95?

### 7. Spread: Range, Variance, Standard Deviation and IQR

#### Why It Matters

Two services can both have a median of 105 ms; one never goes above 120, the other occasionally takes 3 seconds. Users notice the second one. Spread is how much values vary, and in engineering it's often more important than the center: tolerances, jitter, consistency, risk.

#### The Measures

- **Range:** max minus min. Simple, but it depends on just two values, both of them extremes.
- **Variance:** the average squared distance from the mean. For a sample:
$$s^2 = \frac{1}{n-1}\sum_{i=1}^{n}(x_i - \bar x)^2$$
- **Standard deviation (SD):** the square root of the variance, $s = \sqrt{s^2}$. It's in the same units as the data, so it's the one you report: "battery life 9.75 h, SD 0.39 h." Roughly, it's a typical distance of a value from the mean.
- **Interquartile range (IQR):** the spread of the middle half of the data, $Q_3 - Q_1$, where $Q_1$ and $Q_3$ are the 25th and 75th percentiles. Robust to outliers, like the median.
- **Median absolute deviation (MAD):** the median of the distances from the median. Even more robust. Multiplied by about 1.4826 it estimates the SD for normal data, which is what `scale="normal"` does below.

```python
print("range =", latency.max() - latency.min())
print("sample SD (ddof=1) =", round(latency.std(ddof=1), 1))
print("population SD (ddof=0) =", round(latency.std(ddof=0), 1))
q1, q3 = np.percentile(latency, [25, 75])
print("Q1, Q3 =", q1, q3, " IQR =", q3 - q1)
print("MAD (scaled) =", round(stats.median_abs_deviation(latency, scale="normal"), 1))
```

```text
range = 863
sample SD (ddof=1) = 246.1
population SD (ddof=0) = 235.6
Q1, Q3 = 100.5 116.25  IQR = 15.75
MAD (scaled) = 11.9
```

The SD of 246 ms is larger than almost every value in the dataset, which is a red flag that one value is doing all the work. Drop the 960 and the SD falls to 10.3 ms. The IQR (15.75) and scaled MAD (11.9) were telling you that story all along.

#### Why $n-1$? (And STDEV.S vs. STDEV.P)

Dividing by $n - 1$ instead of $n$ is called **Bessel's correction**. The intuition: you measured distances from the *sample* mean $\bar x$, which is by construction as close as possible to your data, so the squared distances come out a bit too small on average. Dividing by $n - 1$ instead of $n$ makes up for it exactly (for the variance). Another way to say it: once you know $\bar x$ and $n-1$ of the values, the last value is fixed, so there are only $n-1$ **degrees of freedom** left to measure spread.

| You have | Spreadsheet | NumPy | pandas |
| :--- | :--- | :--- | :--- |
| A **sample** (almost always) | `=STDEV.S(...)`, `=VAR.S(...)` | `np.std(x, ddof=1)` | `s.std()` (default `ddof=1`) |
| The **whole population** | `=STDEV.P(...)`, `=VAR.P(...)` | `np.std(x)` (default `ddof=0`) | `s.std(ddof=0)` |

> [!CAUTION]
> **NumPy and pandas disagree by default.** `np.std(x)` divides by $n$; `pd.Series(x).std()` divides by $n-1$. With 12 values that's a 4% difference (235.6 vs. 246.1 above); with 5 values it's about 12%. Always say which you mean, and use `ddof=1` for sample data.

#### Coefficient of Variation

To compare spread across things measured on different scales, divide the SD by the mean: the **coefficient of variation** (CV). A 0.39 h SD on a 9.75 h battery is a CV of 4%; a 2 mV SD on a 5 V rail is 0.04%. Only use it for ratio-scale data with a meaningful zero (not °C).

> **Try It Yourself (4 mins):** For the seven board currents from Section 6 (42, 40, 41, 43, 40, 95, 41 mA), compute the sample SD, the population SD and the IQR (use NumPy's default percentile method, which matches `QUARTILE.INC` in spreadsheets). Which measure of spread best describes the six "normal" boards?

### 8. Shape: Histograms, Box Plots, Skew and Outliers

#### Why It Matters

Two numbers (center and spread) can't describe a dataset whose shape is lopsided, has two humps, or has a few extreme values. Plotting the data takes thirty seconds and regularly saves days. The statistician John Tukey built a whole approach around it, called exploratory data analysis: look first, model second.

#### Histograms

A **histogram** chops the number line into bins and draws a bar for how many values land in each. It shows where data piles up, how far it stretches, and whether there's more than one hump.

```python
import matplotlib.pyplot as plt
latency_big = np.random.default_rng(1).lognormal(np.log(110), 0.45, 500)   # 500 simulated response times
plt.hist(latency_big, bins=40)
plt.xlabel("response time (ms)"); plt.ylabel("requests")
plt.savefig("hist.png")
```

Bin width matters: too few bins hide structure, too many make noise look like structure. Try two or three choices before you believe a bump.

![Histogram of 500 response times, piled up near 100 ms with a long tail to the right, and a box plot beneath it showing the median, quartiles and outliers on the right](figures/fig01_shape.svg)

*Figure 3. Five hundred simulated response times. The long right tail pulls the mean (118 ms) above the median (110 ms). The box plot underneath summarizes the same data: the box is the middle 50%, the line inside is the median, and the dots are values beyond the whiskers.*

#### Box Plots

A **box plot** (box-and-whisker plot) draws five numbers: the box runs from $Q_1$ to $Q_3$ with a line at the median, and the whiskers reach to the most extreme values within 1.5 IQR of the box. Points beyond that are drawn individually as potential outliers. Box plots are great for comparing several groups side by side (response times per server, battery life per supplier).

#### Skew

- **Right-skewed** (positive skew): a long tail toward big values. Mean > median. Latencies, incomes, file sizes, repair times, time to failure.
- **Left-skewed** (negative skew): a long tail toward small values. Mean < median. Exam scores on an easy test, age at retirement.
- **Symmetric:** mean ≈ median. Measurement errors, manufacturing dimensions.

The skewness statistic for our 12 latencies is 3.01 (`stats.skew(latency)`): strongly right-skewed, entirely thanks to the 960. Many real-world quantities that can't go below zero but can grow large are right-skewed; taking a logarithm often makes them roughly symmetric, which is why you'll see log scales on latency dashboards.

#### Outliers: Investigate, Don't Delete

Tukey's rule flags values beyond the **fences** at $Q_1 - 1.5\,\text{IQR}$ and $Q_3 + 1.5\,\text{IQR}$. For our latencies the fences are 76.9 and 139.9 ms, so 960 is flagged.

A flag is a question, not a verdict. Ask what produced the value:

- **A recording error** (a typo, a unit mix-up, a sensor glitch): fix it if you can, drop it if you can't, and say so.
- **A different process** (that request hit a cold cache or a garbage-collection pause): it might deserve its own analysis.
- **A real, rare event** (that's what your users sometimes experience): it's the most important value in the dataset. Deleting it makes your service look better and your users no happier.

> [!WARNING]
> **Never drop outliers just because they make a result "cleaner" or significant.** Decide your outlier rule before you look at the outcome, apply it the same way to every group, and report how many points it removed. Otherwise you're tuning the data until it agrees with you (Section 39).

> **Try It Yourself (4 mins):** For the seven board currents (42, 40, 41, 43, 40, 95, 41 mA), compute Tukey's fences. Is 95 flagged? List two questions you'd ask about that board before deciding what to do with it.

### 9. Percentiles, z-Scores and Comparing Apples to Oranges

#### Percentiles

The $k$-th **percentile** is the value below which $k\%$ of the data falls. The median is the 50th; $Q_1$ and $Q_3$ are the 25th and 75th. In operations, high percentiles are the language of service quality: "p95 latency under 200 ms" means 95% of requests finish within 200 ms, and **p99** is what your unluckiest regular users feel.

```python
print("p90, p99 =", np.percentile(latency, [90, 99]).round(1))
```

```text
p90, p99 = [129.  868.7]
```

With only 12 values, the "p99" is just an interpolation between the two largest points and means very little. **High percentiles need lots of data:** to estimate p99 with any stability you want thousands of observations, since only 1% of them land in the tail you're measuring. Spreadsheet: `=PERCENTILE.INC(A2:A13, 0.9)`.

#### z-Scores

A **z-score** says how many standard deviations a value sits from the mean:
$$z = \frac{x - \bar x}{s}$$
It puts different measurements on a common scale. A student scores 82 in physics (class mean 70, SD 8) and 75 in chemistry (mean 60, SD 10). Which is the better result? Physics: $z = (82-70)/8 = 1.5$. Chemistry: $z = (75-60)/10 = 1.5$. Equally impressive relative to the class, despite the different raw scores. Spreadsheet: `=STANDARDIZE(x, mean, sd)`.

#### The 68–95–99.7 Rule

For data that's roughly bell-shaped (normal, Section 16), about **68%** of values lie within 1 SD of the mean, **95%** within 2 SD (1.96, to be exact), and **99.7%** within 3 SD. So a z-score beyond ±3 is rare *if the data is normal*. That "if" matters: for skewed data like latencies, far more than 0.3% of values sit beyond 3 SD, and z-scores computed with an SD inflated by outliers can hide the very outliers you're looking for (the 960 ms request has $z \approx 3.2$ here only because it inflated the SD itself). For skewed data, prefer percentiles or robust z-scores using the median and scaled MAD.

> **Try It Yourself (3 mins):** Resistors from a reel average 1,000 Ω with SD 10 Ω. Lithium cells from a batch average 4.20 V with SD 0.15 V. Which is more unusual: a 1,023 Ω resistor or a 4.60 V cell? Show the z-scores.

### 10. Honest Charts (and How Charts Lie)

#### Why It Matters

A chart is an argument. People believe what they see far faster than what they read, which makes a misleading chart more persuasive than a misleading sentence. Your job is to make charts that show the data honestly, and to read other people's with a skeptical eye.

![Two bar charts of the same battery life data, 41.2 and 42.0 hours. On the left the axis starts at 41 and the second bar looks five times taller; on the right the axis starts at 0 and the bars look almost identical](figures/fig02_axis_trick.svg)

*Figure 4. The same two numbers, 41.2 h and 42.0 h, a 2% difference. With the axis starting at 41 (left) Brand Y looks five times better. With the axis starting at zero (right) the honest picture appears.*

#### The Usual Tricks

| Trick | What it does | The honest version |
| :--- | :--- | :--- |
| **Truncated y-axis on a bar chart** | Turns a 2% difference into a towering one | Bars start at zero; if the difference matters, show it as a difference with an interval |
| **Cherry-picked time window** | Starts the line at a low point so the trend looks dramatic | Show the full history, or explain the window |
| **Dual y-axes** | Two unrelated series appear to move together, depending on how the axes are scaled | Two panels, or index both to 100 at a common start |
| **Area or 3D pictograms** | Doubling the height of an icon quadruples its area, so the eye sees 4× | Plain bars or dots |
| **Missing denominator** | "Crashes doubled!" (because users tripled) | Rates: per user, per 1,000 sessions, per device-day |
| **No uncertainty** | Two bars look different when the difference is within noise | Error bars or intervals, with a note saying what they are |
| **Cumulative totals** | A running total always goes up, hiding a slowdown | Plot the per-period values |

Line charts are a slight exception to "always start at zero": they show change, and a zero baseline can flatten a meaningful trend in, say, body temperature. The rule of thumb is that **bars encode length, so bars must start at zero**; points and lines encode position, so their axis can zoom in, as long as it's labeled.

#### A Checklist for Your Own Charts

- Label both axes with units.
- Start bar charts at zero.
- Show rates, not raw counts, when group sizes differ.
- Show uncertainty (error bars, intervals, or the raw points) when comparing groups.
- Use a log scale for data spanning orders of magnitude, and say so on the axis.
- Prefer dots or bars to pies, 3D and pictograms.
- Put the conclusion in the caption, so a reader knows what to look for, and make sure the chart actually supports it.
- Show the raw data points when there are few of them. With 12 values, a dot plot beats a bar of the mean.

> [!TIP]
> **Show the data, not just the summary.** A bar of the mean with no points or error bar can hide anything: two clusters, one outlier, or three data points. The statistician Francis Anscombe made the point in 1973 with four small datasets that share the same means, variances, correlation and regression line, yet look completely different when plotted.

> **Try It Yourself (5 mins):** Find a chart in a news article, an ad, or your company's dashboards. Run it through the table above: what's on each axis, does the bar chart start at zero, are these counts or rates, and is there any indication of uncertainty? Redraw it on paper the honest way.

## Part 3: Probability: The Language of Uncertainty

Probability is how you reason about things you can't predict one at a time but can predict in bulk: a single coin flip is a mystery, but a thousand flips land near 500 heads with boring reliability. Every test, interval and model in Parts 4 and 5 is built from the ideas here, so this part takes its time.

### 11. Probability: Sample Spaces and the Rules

#### The Idea

A **probability** is a number from 0 (impossible) to 1 (certain) that measures how likely an event is. Two interpretations are both useful:

- **Frequency:** the long-run fraction of times it happens if you repeat the process many times. "The probability this board is defective is 3%" means about 3 in 100 boards are.
- **Degree of belief:** how strongly you should believe something given the evidence. "There's a 70% chance the bug is in the driver" isn't about repetition at all. This is the Bayesian view (Section 29).

The math is the same either way.

#### The Vocabulary

- **Experiment** (in the probability sense): any process with an uncertain outcome. Rolling two dice; powering on a board.
- **Sample space** $S$: the set of all possible outcomes. Two dice: 36 ordered pairs, (1,1) through (6,6).
- **Event:** a set of outcomes you care about. "The sum is 7" = {(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)}.

When all outcomes are equally likely, probability is just counting:
$$P(A) = \frac{\text{outcomes in } A}{\text{outcomes in } S}$$
So $P(\text{sum} = 7) = 6/36 = 1/6$. Counting gets tricky fast (arrangements, combinations, "choose $k$ of $n$"); *The "Pro Enough" Guide to Discrete Math* covers combinatorics properly. When counting gets hard, simulate.

#### The Rules

| Rule | Formula | In words |
| :--- | :--- | :--- |
| Complement | $P(\text{not } A) = 1 - P(A)$ | The chance it doesn't happen |
| Addition (general) | $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ | "A or B": don't double-count the overlap |
| Addition (mutually exclusive) | $P(A \cup B) = P(A) + P(B)$ | When A and B can't both happen |
| Multiplication (independent) | $P(A \cap B) = P(A)\,P(B)$ | "A and B" when one doesn't affect the other |
| Multiplication (general) | $P(A \cap B) = P(A)\,P(B \mid A)$ | Section 12 |

#### The Complement Trick

"At least one" questions are almost always easiest backward. What's the chance of at least one six in four rolls of a die? Directly, you'd have to add up one six, two sixes, three and four. Instead:
$$P(\text{at least one six}) = 1 - P(\text{no sixes}) = 1 - \left(\tfrac{5}{6}\right)^4 \approx 0.518$$
That's the bet the Chevalier de Méré reportedly liked, a slightly-better-than-even wager, and his gambling puzzles are part of what got Pascal and Fermat writing to each other.

Engineers use the same trick for redundancy. Three independent servers each up 99% of the time: the chance **all three** are up is $0.99^3 \approx 0.970$, but the chance **at least one** is up is $1 - 0.01^3 = 0.999999$. Redundancy works, as long as the failures really are independent (they rarely are, completely: a shared power supply or a bad deploy takes them down together).

#### Simulate to Check Yourself

```python
import numpy as np
rng = np.random.default_rng(1)
rolls = rng.integers(1, 7, size=(100_000, 4))
print("P(at least one six) ≈", (rolls == 6).any(axis=1).mean())
```

You'll get about 0.518. Simulation is the Pro Enough secret weapon: when you aren't sure of a formula, a few lines of NumPy give you a reliable check.

> **Try It Yourself (5 mins):** (a) Two fair dice: what's $P(\text{sum} \ge 10)$? Count, then check by simulation. (b) Three independent servers each have 99% uptime. What's the probability that all three are up at a random moment, and that at least one is? (c) Name one real-world reason the servers' failures might not be independent.

### 12. Conditional Probability and Independence

#### The Idea

**Conditional probability** is probability after you learn something. $P(A \mid B)$, read "the probability of A given B," is the chance of A when you already know B happened. It narrows the sample space to just the B outcomes:
$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}$$

#### Worked Example: Defects by Shift

A factory records 1,000 boards in a week:

| | Defective | OK | Total |
| :--- | ---: | ---: | ---: |
| Day shift | 12 | 588 | 600 |
| Night shift | 18 | 382 | 400 |
| **Total** | **30** | **970** | **1,000** |

- $P(\text{defect}) = 30/1000 = 0.030$
- $P(\text{defect} \mid \text{night}) = 18/400 = 0.045$
- $P(\text{defect} \mid \text{day}) = 12/600 = 0.020$
- $P(\text{night} \mid \text{defect}) = 18/30 = 0.60$

Notice that $P(\text{defect} \mid \text{night})$ and $P(\text{night} \mid \text{defect})$ are completely different numbers (0.045 vs. 0.60). Mixing them up is called **the confusion of the inverse**, and it's behind a famous category of courtroom and medical errors. Section 13 is the cure.

A two-way table like this is called a **contingency table**. In pandas, `pd.crosstab(df.shift, df.defective)` builds one from raw rows; spreadsheets do it with a pivot table.

#### Independence

Two events are **independent** if knowing one tells you nothing about the other:
$$P(A \mid B) = P(A) \quad\Longleftrightarrow\quad P(A \cap B) = P(A)\,P(B)$$
Here, $P(\text{defect} \mid \text{night}) = 0.045 \ne 0.030 = P(\text{defect})$, so defects and shift aren't independent in this data. Whether that difference is bigger than chance would produce is a question for the chi-square test in Section 22. (Spoiler: it's borderline.)

#### Common Traps

- **Independent is not the same as mutually exclusive.** Mutually exclusive events (a board is both "passed" and "failed") are as *dependent* as it gets: knowing one happened tells you the other didn't.
- **The gambler's fallacy.** After five reds on a fair roulette wheel, black is not "due." Independent trials have no memory. (Machines, on the other hand, often do: a component that's been running hot for a week is more likely to fail tomorrow.)
- **Sampling without replacement isn't independent.** Draw two cards from a deck: $P(\text{second is an ace} \mid \text{first was an ace}) = 3/51$, not $4/52$.

> **Try It Yourself (4 mins):** (a) Using the shift table, compute $P(\text{day} \mid \text{OK})$. (b) Draw two cards without replacement from a standard 52-card deck. What's the probability both are aces? Give the answer as a fraction and a decimal.

### 13. Bayes' Theorem: Base Rates Rule

#### Why It Matters

Bayes' theorem is how you flip a conditional probability around: from $P(\text{evidence} \mid \text{cause})$, which is what tests and sensors tell you, to $P(\text{cause} \mid \text{evidence})$, which is what you actually want to know. Getting it wrong is one of the most common reasoning errors there is, made by doctors, juries, journalists and engineers tuning alert thresholds.

$$P(H \mid E) = \frac{P(E \mid H)\,P(H)}{P(E)}$$

In words: how much you believe hypothesis $H$ after seeing evidence $E$ = how well $H$ predicts $E$, times how plausible $H$ was before, divided by how common $E$ is overall. The denominator usually expands as $P(E) = P(E \mid H)P(H) + P(E \mid \text{not } H)P(\text{not } H)$.

#### Worked Example: The Medical Test

A disease affects 1% of people. A screening test catches 95% of real cases (**sensitivity** 95%) and correctly clears 95% of healthy people (**specificity** 95%, so a 5% false positive rate). You test positive. What's the chance you have the disease?

Most people guess around 95%. The real answer:
$$P(\text{sick} \mid +) = \frac{0.95 \times 0.01}{0.95 \times 0.01 + 0.05 \times 0.99} \approx 0.161$$

About **16%**. The test is good; the problem is the **base rate**. Healthy people vastly outnumber sick ones, so even a small false positive rate produces more false alarms than real hits.

The easiest way to see it is with **natural frequencies**: imagine 10,000 people.

```mermaid
flowchart TD
    A["10,000 people"] --> B["100 sick (1%)"]
    A --> C["9,900 healthy (99%)"]
    B --> D["95 test positive"]
    B --> E["5 test negative"]
    C --> F["495 test positive (5%)"]
    C --> G["9,405 test negative"]
    D --> H["Positives: 95 + 495 = 590; sick share = 95 / 590 = 16%"]
    F --> H
```

*Figure 5. Natural frequencies make Bayes' theorem obvious: of 590 positive tests, only 95 come from sick people.*

```python
prev, sens, spec = 0.01, 0.95, 0.95
ppv = sens * prev / (sens * prev + (1 - spec) * (1 - prev))
print("P(sick | positive) =", round(ppv, 4))
```

```text
P(sick | positive) = 0.161
```

That number is the **positive predictive value** (PPV). It's why doctors confirm a positive screening result with a second, different test. If a second independent test is also positive, the 16% becomes the new prior, and Bayes gives $P(\text{sick} \mid ++) \approx 78\%$. Evidence accumulates.

#### Worked Example: A Spam Filter

Bayes is also the engine of the classic spam filter (a "naive Bayes" classifier, popularized for email in the early 2000s). Say 40% of incoming mail is spam. The word "winner" appears in 20% of spam and 1% of legitimate mail. An email contains "winner":
$$P(\text{spam} \mid \text{winner}) = \frac{0.20 \times 0.40}{0.20 \times 0.40 + 0.01 \times 0.60} = \frac{0.080}{0.086} \approx 0.930$$
A real filter combines evidence from hundreds of words (treating them as independent, which is the "naive" part) and updates as you mark messages.

#### Base Rates in Engineering

- **Alerting:** an anomaly detector with a 1% false positive rate, run on 10,000 healthy metrics a minute, pages someone about 100 times a minute. If real incidents are rare, nearly every page is a false alarm, and people learn to ignore them.
- **Security scanners:** a scanner that flags 2% of clean files, run on a codebase where 1 file in 10,000 is actually malicious, produces mostly false positives. That's not a reason to skip the scanner; it's a reason to have a triage step.
- **Hiring and interviews, fraud detection, quality inspection:** all the same math.

> [!IMPORTANT]
> **Always ask "out of how many?"** A test's accuracy (sensitivity and specificity) is only half the story. What fraction of positives are real depends just as much on how common the condition is in the group being tested.

> **Try It Yourself (5 mins):** A rare manufacturing defect affects 0.1% of chips. An automated inspection catches 99% of defective chips and wrongly flags 1% of good ones. A chip is flagged. What's the probability it's actually defective? Draw the 100,000-chip natural frequency tree, then check with the formula.

### 14. Random Variables, Expectation and Variance

#### The Idea

A **random variable** is a number whose value comes from a random process: the number of defective boards in a batch, the time until a disk fails, the result of a die roll. Write it with a capital letter, $X$. Its **distribution** says which values it can take and how likely each is.

- **Discrete** random variables take countable values (0, 1, 2, ...). Their distribution is a **probability mass function** (PMF): $P(X = k)$ for each $k$.
- **Continuous** random variables take any value in a range (a voltage, a time). Their distribution is a **probability density function** (PDF), and probabilities are areas under it: $P(a \le X \le b) = \int_a^b f(x)\,dx$. Any single exact value has probability zero; only ranges have positive probability. (*The "Pro Enough" Guide to Calculus* explains densities and areas if the integral sign is new.)
- The **cumulative distribution function** (CDF), $F(x) = P(X \le x)$, works for both, and it's what spreadsheet functions like `NORM.DIST(x, mean, sd, TRUE)` return.

#### Expectation: The Long-Run Average

The **expected value** $E[X]$ (also written $\mu$) is the probability-weighted average of the possible values:
$$E[X] = \sum_k k\,P(X = k)$$
For a fair die, $E[X] = (1+2+3+4+5+6)/6 = 3.5$. You'll never roll a 3.5; it's the average over many rolls.

Expected value is how you price risk. An extended warranty costs \$30. The chance you'll need a \$250 repair in the coverage period is 8%. The expected repair cost is 0.08 × \$250 = \$20, so on average the warranty costs you \$10 more than it saves. (That's exactly how the seller makes money. Whether it's still worth it depends on whether a surprise \$250 bill would hurt you, which is a question about risk tolerance, not averages. *The "Pro Enough" Guide to Personal Finance & Wealth Building* covers insurance thinking.)

#### Variance: How Much It Wobbles

$$\mathrm{Var}(X) = E\big[(X - \mu)^2\big], \qquad \mathrm{SD}(X) = \sqrt{\mathrm{Var}(X)}$$
For a fair die, $\mathrm{Var}(X) = 35/12 \approx 2.917$ and $\mathrm{SD} \approx 1.708$.

#### The Rules That Do the Heavy Lifting

| Rule | Formula | Why you care |
| :--- | :--- | :--- |
| Scaling | $E[aX + b] = aE[X] + b$; $\mathrm{Var}(aX+b) = a^2\mathrm{Var}(X)$ | Unit conversions; adding a constant doesn't change spread |
| Sums | $E[X + Y] = E[X] + E[Y]$ | Always true, even if dependent |
| Sums of independent | $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y)$ | Tolerance stack-up: variances add, SDs don't |
| Mean of $n$ independent copies | $\mathrm{SD}(\bar X) = \sigma/\sqrt{n}$ | Why averaging reduces noise (Section 17) |

The third row is a classic engineering tool. Stack three parts whose thicknesses each have SD 0.03 mm, independently: the SD of the total is $\sqrt{3 \times 0.03^2} \approx 0.052$ mm, not $3 \times 0.03 = 0.09$ mm. Random errors partly cancel. (Worst-case stack-up uses the 0.09; statistical stack-up uses the 0.052. Know which one your spec calls for.)

> **Try It Yourself (4 mins):** Let $X$ be the number of heads in three fair coin flips. (a) List the possible values and their probabilities. (b) Compute $E[X]$ and $\mathrm{Var}(X)$. (c) Check both with a 100,000-trial NumPy simulation.

### 15. Discrete Distributions: Bernoulli, Binomial and Poisson

Certain distributions show up again and again because the processes behind them are common. Learn to recognize the process, and you'll know which distribution to reach for.

#### Bernoulli: One Yes/No Trial

A single trial with success probability $p$: $X = 1$ with probability $p$, $X = 0$ otherwise. $E[X] = p$, $\mathrm{Var}(X) = p(1-p)$. One visitor converts or doesn't; one board passes or fails.

#### Binomial: How Many Successes in $n$ Trials

Count the successes in $n$ independent Bernoulli trials with the same $p$:
$$P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}, \qquad E[X] = np, \qquad \mathrm{Var}(X) = np(1-p)$$
The $\binom{n}{k}$ ("$n$ choose $k$") counts the ways to arrange $k$ successes among $n$ trials.

**Example:** a batch of 20 boards, each defective with probability 0.05, independently.

```python
from scipy import stats
b = stats.binom(20, 0.05)
print("P(0 defects) =", round(b.pmf(0), 4))
print("P(2 or more) =", round(b.sf(1), 4))    # sf(k) = P(X > k)
```

```text
P(0 defects) = 0.3585
P(2 or more) = 0.2642
```

So a perfect batch happens only about 36% of the time, even though the expected number of defects is just 1. Spreadsheet: `=BINOM.DIST(0, 20, 0.05, FALSE)` for exactly 0; `=1 - BINOM.DIST(1, 20, 0.05, TRUE)` for 2 or more.

**Watch for:** the "independent, same $p$" assumptions. Defects often cluster (a bad reel of parts affects a run of boards), which makes real data more spread out than the binomial predicts.

#### Poisson: How Many Events in an Interval

Count events that happen independently at a steady average rate $\lambda$ per interval: errors per hour, lockups per device-month, customers per minute, radioactive decays per second.
$$P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}, \qquad E[X] = \mathrm{Var}(X) = \lambda$$

**Example:** a server logs an average of 3 errors per hour.

```python
p = stats.poisson(3)
print("P(0 errors in an hour) =", round(p.pmf(0), 4))
print("P(6 or more) =", round(p.sf(5), 4))
```

```text
P(0 errors in an hour) = 0.0498
P(6 or more) = 0.0839
```

So an hour with 6 or more errors turns up about once every 12 hours by chance alone. If your alert fires at 6 errors an hour, expect it to cry wolf. Spreadsheet: `=POISSON.DIST(0, 3, FALSE)`.

The Poisson's signature is **mean = variance**. Real count data often has variance bigger than the mean (**overdispersion**), a sign that the rate itself varies between units or over time. You'll check for exactly that in Section 36. The Poisson is also the binomial's limit when $n$ is large and $p$ is small, so it's a good approximation for "rare event among many chances."

> **Try It Yourself (5 mins):** (a) Boards have a 2% defect rate. In a batch of 50, what's the probability of zero defects, and of three or more? (b) A website averages 2 sign-ups per hour. What's the probability of 5 or more in a given hour, and of an hour with none?

### 16. Continuous Distributions: Uniform, Normal and Exponential

#### Uniform

Every value in $[a, b]$ equally likely. Random number generators produce uniform numbers, and everything else is built from them. Rounding error on a reading is roughly uniform within half a digit, which is why a ±0.5-digit display resolution contributes an SD of $1/\sqrt{12}$ of a digit (about 0.29) to measurement uncertainty.

#### Normal (Gaussian)

The bell curve, with mean $\mu$ and SD $\sigma$:
$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\exp\!\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$$
It shows up whenever many small, independent effects add together (Section 17 explains why): measurement errors, manufacturing dimensions, heights, sums and averages of almost anything. The **standard normal** has $\mu = 0$, $\sigma = 1$; any normal value converts to it with a z-score.

**Example:** resistors with mean 1,000 Ω and SD 10 Ω. What fraction falls outside a ±2% band (980–1,020 Ω)?

```python
n = stats.norm(1000, 10)
print("P(outside 980..1020) =", round(1 - (n.cdf(1020) - n.cdf(980)), 4))
```

```text
P(outside 980..1020) = 0.0455
```

That's the "95% within 2 SD" rule in action: ±20 Ω is exactly ±2 SD. Spreadsheet: `=1 - (NORM.DIST(1020,1000,10,TRUE) - NORM.DIST(980,1000,10,TRUE))`.

**Watch for:** the tails. Real data often has fatter tails than the normal predicts, so "a 5-sigma event should never happen" is only true if the data is genuinely normal out there, which you usually can't check with the data you have.

#### Exponential

Waiting time until the next event in a Poisson process: time between requests, time to failure of a component with a constant failure rate. With mean $\theta$ (and rate $\lambda = 1/\theta$):
$$P(T > t) = e^{-t/\theta}$$

**Example:** a part with a mean life of 2,000 hours (constant failure rate).

```python
e = stats.expon(scale=2000)
print("P(survive 1000 h) =", round(e.sf(1000), 4), " median life =", round(e.median(), 1))
```

```text
P(survive 1000 h) = 0.6065  median life = 1386.3
```

Two surprises. First, the median life (1,386 h) is well below the mean (2,000 h): it's right-skewed. Second, the exponential is **memoryless**: a part that has already run 2,000 hours has the same 61% chance of surviving another 1,000 as a brand-new one. That's realistic for random shocks (a lightning strike doesn't care how old your router is), and unrealistic for wear-out (bearings, batteries, hinges). Section 30 returns to this.

#### Two Helpers You'll Meet in Part 4

- The **t-distribution** looks like a normal with fatter tails. It's what you use when you estimate the SD from a small sample; the fewer the data, the fatter the tails. With more than about 30 degrees of freedom it's nearly normal.
- The **chi-square** ($\chi^2$) distribution is the sum of squared standard normals. It's skewed right and shows up in tests on counts and variances.

![A grid of six small plots: a binomial with 20 trials and 5% success, a Poisson with mean 3, a normal centered at 1000, an exponential with mean 2000, a t-distribution with 3 degrees of freedom compared to a normal, and chi-square curves for 1, 4 and 8 degrees of freedom](figures/fig03_distributions.svg)

*Figure 6. The distributions that matter, with the parameters used in this part's examples. The t has fatter tails than the normal; the chi-square shifts right and becomes more symmetric as its degrees of freedom grow.*

| Process | Distribution | Example |
| :--- | :--- | :--- |
| One yes/no | Bernoulli | A visitor converts |
| Count of yes in $n$ tries | Binomial | Defective boards in a batch of 20 |
| Count of events in time/space | Poisson | Errors per hour, lockups per device-month |
| Sum or average of many small effects | Normal | Measurement error, average of 30 readings |
| Waiting time at a constant rate | Exponential | Time between requests, time to random failure |
| Mean of a small sample, SD estimated | t | 12 battery tests |
| Sum of squared normal deviations | Chi-square | Contingency tables, variance tests |

> **Try It Yourself (5 mins):** (a) Shaft diameters are normal with mean 10.00 mm and SD 0.02 mm; the spec is 9.96–10.04 mm. What fraction is out of spec? (b) A fan has a constant failure rate with mean life 5,000 hours. What's the chance it fails in its first 1,000 hours?

### 17. The Law of Large Numbers and the Central Limit Theorem

These two theorems are why statistics works at all. One says averages settle down; the other says what shape they settle into.

#### The Law of Large Numbers

As you collect more independent observations, the sample average gets closer to the true mean. Flip a fair coin:

```python
rng = np.random.default_rng(42)
flips = rng.integers(0, 2, 100_000)
for k in (10, 100, 1000, 100_000):
    print(f"heads fraction after {k}:", flips[:k].mean())
```

```text
heads fraction after 10: 0.4
heads fraction after 100: 0.52
heads fraction after 1000: 0.509
heads fraction after 100000: 0.50089
```

It doesn't happen by "evening out" (the coin has no memory, Section 12); early wobbles just get diluted by the huge number of later flips. And it's about *averages*, not counts: after 100,000 flips the number of heads can easily be a few hundred away from 50,000, even as the fraction homes in on 0.5.

The practical message is the insurance company's business model and the casino's: individual outcomes are unpredictable, but averages over many are reliable.

#### The Central Limit Theorem

The CLT says something stronger and more surprising: **the average of many independent values is approximately normal, almost regardless of the shape of the individual values**, with
$$\bar X \approx \text{Normal}\!\left(\mu,\ \frac{\sigma}{\sqrt n}\right)$$

Take wait times that are exponential (strongly skewed, mean 2 minutes, SD 2 minutes). Average 30 of them, and repeat that 10,000 times:

```python
waits = rng.exponential(scale=2.0, size=(10_000, 30))
means = waits.mean(axis=1)
print("mean of means =", round(means.mean(), 3), " sd of means =", round(means.std(ddof=1), 3),
      " theory 2/sqrt(30) =", round(2 / np.sqrt(30), 3))
print("skew raw =", round(stats.skew(waits.ravel()), 2), " skew of means =", round(stats.skew(means), 2))
```

```text
mean of means = 1.996  sd of means = 0.369  theory 2/sqrt(30) = 0.365
skew raw = 2.01  skew of means = 0.36
```

The raw waits have a skewness of 2; their averages of 30 have shrunk it to 0.36, already close to a symmetric bell.

![Three histograms of simulated averages of exponential wait times: averages of 1 value are strongly skewed, averages of 5 are less skewed, and averages of 30 look like a bell curve that matches an overlaid normal curve](figures/fig04_clt.svg)

*Figure 7. The central limit theorem in action. Averages of 1, 5 and 30 exponential wait times (10,000 repeats each). The red curve is the normal the CLT predicts.*

#### Why the CLT Matters So Much

1. **It explains why the normal is everywhere.** Many measured quantities are sums of many small independent effects.
2. **It powers inference.** Even when your data isn't normal, the *sample mean* is approximately normal for decent $n$, so normal-based confidence intervals and tests for means work (Part 4).
3. **It quantifies the payoff of more data:** the SD of an average is $\sigma/\sqrt n$. To halve the noise, you need four times the data. To cut it by 10, you need 100 times.

> [!CAUTION]
> **"$n \ge 30$" is a rule of thumb, not a law.** For mildly skewed data the CLT kicks in quickly; for heavily skewed data (a few huge values, like revenue per user or latencies with rare multi-second outliers) you may need hundreds or thousands before the average behaves. When in doubt, simulate or bootstrap (Section 24). And the CLT needs independence: averaging 30 readings that all share the same calibration error doesn't average that error away.

> **Try It Yourself (5 mins):** Modify the simulation to average 100 exponential waits (mean 2) instead of 30. What SD of the averages does the CLT predict? What do you get from 10,000 simulated averages? Then try averages of 2 and plot a histogram: does it look normal yet?

## Part 4: Inference: From a Sample to a Claim

Inference is the jump from "here's what we saw in our sample" to "here's what we think is true in general, and how sure we are." This part builds the toolkit in order: how much an estimate wobbles (standard error), a range of plausible values (confidence intervals), a yes/no framework for "is this real?" (hypothesis tests), how to plan an experiment big enough to find what you're looking for (power), the everyday tests, and the computer-age shortcuts that work when the formulas don't.

The running example is a battery spec. Marketing says the gadget runs 10 hours. QA tests 12 units:

```python
battery = np.array([9.6, 10.4, 9.1, 9.9, 10.2, 9.4, 9.7, 10.1, 9.3, 9.8, 9.5, 10.0])
```

### 18. Estimates and the Standard Error

#### The Idea

The sample mean, 9.75 hours, is a **point estimate** of the true mean battery life $\mu$ of every unit the factory builds. Test a different 12 units and you'd get a different number. The **standard error** (SE) measures how much the estimate would bounce around from sample to sample. It's the standard deviation of the estimate itself, not of the data.

For a mean:
$$\mathrm{SE}(\bar x) = \frac{s}{\sqrt n}$$

```python
n = battery.size
m, s = battery.mean(), battery.std(ddof=1)
se = s / np.sqrt(n)
print(f"n={n} mean={m:.3f} sd={s:.3f} se={se:.3f}")
```

```text
n=12 mean=9.750 sd=0.390 se=0.112
```

Read it like this: individual batteries vary by about 0.39 h around their average (that's the SD, a property of the batteries), but the *average of 12* is only uncertain by about 0.11 h (that's the SE, a property of your estimate). Both are useful; they answer different questions. Mixing them up is a classic mistake, and so is a chart with error bars that doesn't say which one they show.

#### The Square-Root Law

The SE shrinks as $1/\sqrt n$, so precision gets expensive. To get the SE down to 0.05 h with this much battery-to-battery variation, you'd need $n = (s / 0.05)^2 \approx 61$ units, five times as many for a bit more than twice the precision.

#### For a Proportion

If 46 of 500 users hit an error, the estimate is $\hat p = 46/500 = 0.092$, and
$$\mathrm{SE}(\hat p) = \sqrt{\frac{\hat p(1-\hat p)}{n}} = \sqrt{\frac{0.092 \times 0.908}{500}} \approx 0.0129$$
About 1.3 percentage points.

#### Good Estimators

An estimator is **unbiased** if it's right on average over many samples (the sample mean is; the sample variance with $n-1$ is), and **consistent** if it closes in on the truth as $n$ grows. Being right on average isn't the whole story: an estimator with a little bias but much less wobble can be more useful in practice, which is the idea behind many modern methods. For this guide: sample means and proportions are excellent default estimators.

> **Try It Yourself (3 mins):** (a) A sample of 25 parts has SD 4 g. What's the standard error of the mean weight? How many parts would you need to halve it? (b) Compute the SE for the error rate of 46 users out of 500, and say in one sentence what it means.

### 19. Confidence Intervals: What 95% Actually Means

#### The Idea

A point estimate alone hides its uncertainty. A **confidence interval** (CI) gives a range of plausible values for the parameter. For a mean, the standard 95% CI is
$$\bar x \pm t^{*} \times \mathrm{SE}$$
where $t^{*}$ is the value from a t-distribution with $n - 1$ degrees of freedom that leaves 2.5% in each tail. With large $n$ it approaches 1.96, the normal value; with small $n$ it's bigger, to account for the extra uncertainty of estimating $s$ from few data.

```python
from scipy import stats
tcrit = stats.t.ppf(0.975, n - 1)
print(f"t* = {tcrit:.3f}  CI = ({m - tcrit*se:.2f}, {m + tcrit*se:.2f})")
# or in one line:
print(stats.t.interval(0.95, n - 1, loc=m, scale=se))
```

```text
t* = 2.201  CI = (9.50, 10.00)
```

The upper end is 9.998 h before rounding, just under the claimed 10. Spreadsheet: `=CONFIDENCE.T(0.05, STDEV.S(A2:A13), COUNT(A2:A13))` returns the half-width (0.248 here); add and subtract it from the mean.

#### What "95% Confident" Really Means

This is the most misread number in statistics. The precise statement:

> If you repeated the whole procedure (take 12 batteries, compute the interval) many times, about 95% of the intervals you'd build would contain the true mean.

The 95% is a property of the **method**, not of this particular interval. Once you've computed (9.50, 10.00), the true mean is either in it or not; you just don't know which. In everyday language, "we're 95% confident the true mean is between 9.50 and 10.00 h" is fine, as long as you remember what it's shorthand for.

![Fifty vertical confidence intervals from simulated repeats of a battery experiment, scattered around a dashed line at the true mean of 10 hours. Most are blue and cross the line; three are red and miss it](figures/fig05_ci_coverage.svg)

*Figure 8. Fifty repeats of the experiment (12 batteries each, true mean 10 h). Each vertical line is one 95% CI. Three of the fifty miss the true value (red), close to the 5% you'd expect. Across 10,000 simulated repeats, 94.65% of the intervals covered it.*

What a 95% CI is **not**:

- Not "95% of the data falls in this range." That's a much wider range (a prediction or tolerance interval); the CI is about the *mean*.
- Not "there's a 95% probability the true value is in this specific interval" in the strict frequentist sense (a Bayesian **credible interval** does mean that, Section 29).
- Not a guarantee against bias. If your sampling is biased (Section 4), the interval is confidently centered on the wrong answer.

#### What Makes an Interval Narrower

- **More data** (the $\sqrt n$ in the SE).
- **Less variable data** (better measurement, more uniform process).
- **Lower confidence** (a 90% CI is narrower than a 95% CI; it's also wrong more often).

#### Intervals for Proportions

For proportions, the simple $\hat p \pm 1.96\,\mathrm{SE}$ (called the Wald interval) behaves badly for small samples or proportions near 0 or 1. Use the **Wilson** interval instead; it's one line in statsmodels:

```python
from statsmodels.stats.proportion import proportion_confint
print(np.round(proportion_confint(46, 500, method="wilson"), 4))
```

```text
[0.0697 0.1205]
```

The error rate is plausibly anywhere from 7.0% to 12.1%.

> [!TIP]
> **Report intervals, not just point estimates.** "Battery life 9.75 h (95% CI 9.50 to 10.00)" tells your reader how much to trust the number. "9.75 h" alone invites them to treat it as exact.

> **Try It Yourself (5 mins):** Eight readings of a 3.3 V rail: 3.29, 3.31, 3.30, 3.33, 3.28, 3.30, 3.32, 3.31 V. Compute the mean, the SE, and a 95% t-interval for the true mean voltage. Then decide whether this statement is right: "95% of readings from this rail will fall inside that interval."

### 20. Hypothesis Testing and p-Values

#### The Idea

A hypothesis test is a structured way to ask: "Could chance alone plausibly produce data like this?" It's proof by contradiction with a probability attached.

1. **Null hypothesis** $H_0$: the boring explanation. "The true mean battery life is 10 h." "The new page converts the same as the old one."
2. **Alternative hypothesis** $H_1$: what you suspect instead. "The true mean is not 10 h" (two-sided) or "is less than 10 h" (one-sided).
3. **Test statistic:** a number measuring how far the data is from what $H_0$ predicts, in units of noise. For a mean:
$$t = \frac{\bar x - \mu_0}{\mathrm{SE}} = \frac{9.75 - 10}{0.1126} \approx -2.22$$
4. **p-value:** the probability, *if $H_0$ were true*, of getting a test statistic at least as extreme as the one you got.
5. **Decision:** if the p-value is below a threshold $\alpha$ chosen in advance (commonly 0.05), "reject $H_0$"; otherwise "fail to reject $H_0$."

```python
t, p = stats.ttest_1samp(battery, 10.0)
print(f"t = {t:.3f}  two-sided p = {p:.4f}")
```

```text
t = -2.223  two-sided p = 0.0481
```

If the true mean really were 10 h, samples of 12 would land this far from 10 (in either direction) only about 4.8% of the time. That's below 0.05, so by the usual convention you reject the 10-hour claim. Note how this matches Section 19: the 95% CI (9.50, 9.998) just barely excludes 10. A two-sided test at $\alpha = 0.05$ and a 95% CI always agree like that.

Spreadsheets have no one-sample t-test function, but you can build it: compute $t$ in a cell, then `=T.DIST.2T(ABS(t), n-1)` gives the two-sided p-value.

#### What a p-Value Is Not

In 2016 the American Statistical Association took the unusual step of publishing a formal statement on p-values (Wasserstein and Lazar, *The American Statistician*), because misuse had become so widespread. Its six principles, in paraphrase:

1. A p-value measures how incompatible the data is with a specified statistical model (usually the null hypothesis).
2. It is **not** the probability that the null hypothesis is true, nor the probability that the data was produced by chance alone.
3. Scientific conclusions and business or policy decisions shouldn't rest only on whether a p-value passes a threshold.
4. Proper inference requires full reporting and transparency (every analysis you ran, not just the one that "worked").
5. A p-value doesn't measure the size of an effect or its importance.
6. By itself, a p-value isn't a good measure of evidence for a model or hypothesis.

So $p = 0.048$ does **not** mean "there's a 4.8% chance the 10-hour claim is true," and it doesn't mean the shortfall is big enough to matter. It means the data would be a bit surprising if the claim were exactly true.

#### "Fail to Reject" Is Not "Accept"

A large p-value means the data is compatible with $H_0$, not that $H_0$ is true. With 3 units instead of 12, you might get $p = 0.3$ for the same real shortfall, simply because you didn't collect enough data to tell. **Absence of evidence is not evidence of absence**, especially with small samples (Section 21 makes this precise).

#### One-Sided vs. Two-Sided

A one-sided test ($H_1$: mean < 10) halves the p-value here (0.024), because it only counts surprises in one direction. Use one-sided tests only when you decided the direction *before* seeing the data and a result in the other direction would genuinely be treated the same as no effect. Switching to one-sided after seeing the data is a quiet way of cheating.

> [!WARNING]
> **0.05 is a convention, not a law of nature.** Fisher suggested it as a rough guide in the 1920s. A result at $p = 0.049$ is not meaningfully different from one at $p = 0.051$. Report the actual p-value, the effect size and its confidence interval, and let the reader see the whole picture.

> **Try It Yourself (4 mins):** You flip a coin 100 times and get 60 heads. Use `stats.binomtest(60, 100, 0.5)` to get the two-sided p-value. At $\alpha = 0.05$, do you reject "the coin is fair"? Does that prove the coin is fair? What's the one-sided p-value, and when (if ever) would it be legitimate to use it?

### 21. Errors, Power and Effect Size

#### Two Ways to Be Wrong

| | $H_0$ actually true | $H_0$ actually false |
| :--- | :--- | :--- |
| **Reject $H_0$** | **Type I error** (false positive), probability $\alpha$ | Correct: you found a real effect (probability = **power**) |
| **Fail to reject** | Correct | **Type II error** (false negative), probability $\beta$ |

- **Type I** is the smoke alarm going off with no fire: you announce an effect that isn't there. You control it directly by choosing $\alpha$.
- **Type II** is the fire with no alarm: a real effect, missed because the test was too weak to see it.
- **Power** $= 1 - \beta$ is the probability of detecting an effect of a given size, if it's really there. Convention aims for 80% or more.

![Two bell curves along a test-statistic axis: a black one centered at zero for when the null hypothesis is true, and a blue one shifted right for when a real effect exists. The far tails of the black curve beyond a dashed critical line are shaded red as alpha; the part of the blue curve beyond the line is shaded as power, and the part below it as beta](figures/fig06_power.svg)

*Figure 9. The trade-off in one picture. Moving the critical line right lowers $\alpha$ (fewer false alarms) but grows $\beta$ (more misses). The only way to shrink both is to pull the two curves apart: a bigger effect, or more data so each curve gets narrower. Here power is 0.70.*

#### Effect Size

A p-value mixes two things: how big the effect is and how much data you have. With enough data, a trivially small difference becomes "statistically significant." So always report an **effect size**, a measure of *how big*, in units someone cares about:

- **Raw difference with a CI**, in the original units: "the new firmware draws 0.8 mA less (95% CI 0.4 to 1.2 mA)." Usually the most useful.
- **Relative difference:** "conversion up 20%" (always alongside the absolute: "from 4.0% to 4.8%").
- **Standardized difference (Cohen's $d$):** the difference in means divided by the SD. Rough conventions call 0.2 small, 0.5 medium and 0.8 large, but what's "large" depends entirely on context. Our battery shortfall is $d = (9.75 - 10)/0.39 \approx -0.64$.

**Statistical significance is not practical significance.** A 0.1% speedup can be highly significant with a million requests and still not worth the code it took. A 15% speedup can be non-significant with 8 requests and still be worth investigating further.

#### Planning Sample Size: Power Analysis

Before an experiment, ask: how many units do I need to have a good chance of detecting the smallest effect I'd care about? You need four ingredients: $\alpha$, the desired power, the effect size, and the variability.

```python
from statsmodels.stats.power import TTestIndPower
pw = TTestIndPower()
print("n per group, d=0.5:", round(pw.solve_power(effect_size=0.5, alpha=0.05, power=0.8), 1))
print("n per group, d=0.2:", round(pw.solve_power(effect_size=0.2, alpha=0.05, power=0.8), 1))
print("power with n=20/group, d=0.5:", round(pw.power(effect_size=0.5, nobs1=20, alpha=0.05), 3))
```

```text
n per group, d=0.5: 63.8
n per group, d=0.2: 393.4
power with n=20/group, d=0.5: 0.338
```

So detecting a medium effect needs about 64 units per group; a small one needs about 394. And a study with 20 per group has only a one-in-three chance of detecting a real medium effect: an **underpowered** study that will mostly report "no significant difference," which people will then misread as "no difference."

> [!TIP]
> **Halving the effect you want to detect quadruples the sample you need.** Before an experiment, decide the *smallest effect worth knowing about*, and size the study for that. If the answer is "more units than we can afford," it's better to know before you start.

> **Try It Yourself (4 mins):** (a) How many units per group do you need to detect $d = 0.3$ with 80% power at $\alpha = 0.05$? (b) Without running code, roughly how many would you need for $d = 0.15$? Then check.

### 22. The Common Tests: t-Tests, Proportions and Chi-Square

You don't need dozens of tests. A handful covers most everyday questions, and choosing between them mostly depends on what kind of data you have and how it was collected.

```mermaid
flowchart TD
    A["What are you comparing?"] --> B["Means of a numeric outcome"]
    A --> C["Proportions or counts in categories"]
    B --> D["One group vs a fixed value: one-sample t"]
    B --> E["Two groups: are the units paired?"]
    E -->|Yes| F["Paired t (or Wilcoxon signed-rank)"]
    E -->|No| G["Welch two-sample t (or Mann-Whitney)"]
    B --> H["Three or more groups: ANOVA (or Kruskal-Wallis)"]
    C --> I["Two proportions: z-test"]
    C --> J["Table of counts: chi-square"]
```

*Figure 10. Choosing a common test. The test in parentheses is the nonparametric alternative (Section 23) for skewed data or outliers.*

#### Two Independent Groups: Welch's t-Test

Supplier A's and supplier B's batteries, ten of each:

```python
A = np.array([9.6, 10.4, 9.1, 9.9, 10.2, 9.4, 9.7, 10.1, 9.3, 9.8])
B = np.array([10.3, 10.6, 9.9, 10.8, 10.1, 10.5, 10.0, 10.7, 10.2, 10.4])
res = stats.ttest_ind(B, A, equal_var=False)
print(f"diff={B.mean()-A.mean():.2f}  t={res.statistic:.3f}  p={res.pvalue:.5f}")
print("95% CI for difference:", res.confidence_interval())
```

```text
diff=0.60  t=3.697  p=0.00187
95% CI for difference: (0.257, 0.943)
```

Supplier B's batteries last about 0.6 h longer (95% CI 0.26 to 0.94 h). `equal_var=False` gives **Welch's t-test**, which doesn't assume the two groups have the same spread. Use it by default; when the spreads are similar it gives nearly the same answer as the classic version, and when they aren't it's the one that's right. Spreadsheet: `=T.TEST(A2:A11, B2:B11, 2, 3)` (2 tails, type 3 = unequal variances).

#### Paired Data: The Paired t-Test

If the *same* units are measured twice, analyze the differences. Eight boards' current draw before and after a firmware change (mA):

```python
before = np.array([41.2, 39.8, 42.5, 40.1, 43.0, 41.7, 40.6, 42.2])
after  = np.array([40.1, 39.5, 41.0, 39.9, 41.8, 40.9, 40.2, 41.1])
print(stats.ttest_rel(before, after))      # paired
print(stats.ttest_ind(before, after))      # WRONG for this design
```

The paired test gives a mean reduction of 0.825 mA, $t = 4.89$, $p = 0.0018$. The (wrong) unpaired test gives $p = 0.11$. Pairing removes the board-to-board variation (some boards just draw more), leaving only the change you care about. Same data, opposite conclusions: the design determines the test. Spreadsheet: `=T.TEST(before, after, 2, 1)` (type 1 = paired).

#### Two Proportions: The z-Test

46 of 500 users hit an error on the old app build; 29 of 500 on the new one:

```python
from statsmodels.stats.proportion import proportions_ztest
z, p = proportions_ztest([46, 29], [500, 500])
print(f"z={z:.3f} p={p:.4f}")
```

```text
z=2.041 p=0.0412
```

The error rate fell from 9.2% to 5.8%, and that drop would be unusual (p ≈ 0.04) if the true rates were equal.

#### Counts in a Table: Chi-Square

Back to the defects-by-shift table from Section 12. The **chi-square test of independence** compares the observed counts to what you'd expect if shift and defects were unrelated:
$$\chi^2 = \sum \frac{(\text{observed} - \text{expected})^2}{\text{expected}}$$

```python
chi2, p, dof, expected = stats.chi2_contingency([[12, 588], [18, 382]], correction=False)
print(f"chi2={chi2:.3f} dof={dof} p={p:.4f}")
```

```text
chi2=5.155 dof=1 p=0.0232
```

With no relationship you'd expect 18 defects on days and 12 on nights (the 30 defects split 60/40 like the boards); you saw the reverse. A p-value of 0.023 is moderate evidence of a real shift difference, worth a look at the night line, not proof of anything. (For a 2×2 table, this test is equivalent to the two-proportion z-test: $z^2 = \chi^2$.) Keep expected counts at about 5 or more per cell; for smaller tables use `stats.fisher_exact`. Spreadsheet: `=CHISQ.TEST(observed_range, expected_range)`.

The same idea tests a **goodness of fit**: is a die fair? 120 rolls give counts 14, 22, 18, 25, 16, 25 for faces 1–6. `stats.chisquare([14, 22, 18, 25, 16, 25])` gives $\chi^2 = 5.50$, $p = 0.36$: entirely consistent with a fair die. Real randomness is lumpier than people expect.

> **Try It Yourself (5 mins):** An old build crashed in 30 of 1,000 sessions; a new build in 18 of 1,000. (a) Run a two-proportion z-test. Is the drop significant at 0.05? (b) Run the same comparison as a 2×2 chi-square (`correction=False`) and confirm $z^2 \approx \chi^2$. (c) What would you tell the team?

### 23. ANOVA and Nonparametric Alternatives

#### More Than Two Groups: ANOVA

Comparing three capacitor suppliers' ESR measurements (mΩ) with three separate t-tests inflates your false-positive rate (Section 31 explains why). **One-way analysis of variance** (ANOVA) asks a single question first: are all the group means equal? It compares the variation *between* group means to the variation *within* groups; their ratio is the **F statistic**.

```python
s1 = np.array([52, 48, 50, 55, 49, 51])
s2 = np.array([47, 45, 49, 46, 44, 48])
s3 = np.array([53, 56, 51, 54, 57, 52])
F, p = stats.f_oneway(s1, s2, s3)
print(f"F={F:.2f} p={p:.6f}")
print(stats.tukey_hsd(s1, s2, s3))
```

Means are 50.8, 46.5 and 53.8 mΩ; $F = 16.27$, $p = 0.00018$. ANOVA only says "not all equal." To find *which* differ, run a **post-hoc** test that corrects for multiple comparisons. Tukey's HSD gives adjusted p-values of 0.011 for supplier 1 vs. 2, 0.083 for 1 vs. 3, and 0.0001 for 2 vs. 3: supplier 2 is clearly lower than supplier 3, and the other gaps are less certain.

ANOVA assumes roughly normal data within groups and similar spreads. It extends to two or more factors at once (two-way ANOVA: supplier *and* temperature), which in practice is easiest to run as a regression (Section 28). Excel's Analysis ToolPak add-in has single-factor ANOVA.

#### Nonparametric Tests: When the Data Misbehaves

t-tests and ANOVA compare means and lean on approximate normality. When data is heavily skewed, has outliers, or is ordinal (1–5 ratings), **rank-based** tests are safer. They replace values with their ranks, so one extreme value can't dominate.

| Parametric | Nonparametric alternative | Compares |
| :--- | :--- | :--- |
| Welch two-sample t | Mann–Whitney U (Wilcoxon rank-sum) | Whether one group tends to have larger values |
| Paired t | Wilcoxon signed-rank | Whether paired differences tend to be positive or negative |
| One-way ANOVA | Kruskal–Wallis | Whether any group tends to differ |

Response times for two server configurations, where one config had a single 410 ms hiccup:

```python
fast = np.array([88, 92, 95, 90, 87, 410, 93, 91])
slow = np.array([97, 101, 99, 104, 96, 100, 98, 102])
print("Welch p =", round(stats.ttest_ind(fast, slow, equal_var=False).pvalue, 4))
print("Mann-Whitney p =", round(stats.mannwhitneyu(fast, slow).pvalue, 4))
```

```text
Welch p = 0.461
Mann-Whitney p = 0.0104
```

Seven of eight "fast" requests beat every "slow" one, but the 410 ms outlier inflates the fast group's mean and SD so much that the t-test sees nothing. Mann–Whitney sees the clear pattern. For the capacitor suppliers, `stats.kruskal(s1, s2, s3)` gives $p = 0.0023$, agreeing with ANOVA.

Nonparametric tests aren't free: with genuinely normal data they're a little less powerful, and they answer a slightly different question (about typical ranks, not means). If the mean is what matters (total cost, total energy), the bootstrap in Section 24 is often the better alternative.

> **Try It Yourself (4 mins):** Compare suppliers 1 and 2 from the ESR example with both Welch's t-test and Mann–Whitney. Do they agree? Which would you report, and why?

### 24. Bootstrapping and Permutation Tests

#### Why It Matters

The formulas in Sections 18–23 come with assumptions (normality, large samples, a known formula for the SE). For many statistics, like a median, a p95, a ratio, or a trimmed mean, there's no simple formula at all. The computer-age answer, made practical by cheap computing from the late 1970s on, is to **simulate the sampling process using the data itself**.

#### The Bootstrap: Confidence Intervals for Anything

Idea: your sample is the best picture you have of the population. So pretend it *is* the population, draw many new samples from it **with replacement** (same size as the original), compute your statistic on each, and look at how much it varies.

```python
latency = np.array([112, 98, 105, 120, 101, 97, 130, 108, 99, 104, 115, 960])
rng = np.random.default_rng(2026)
boots = np.array([np.median(rng.choice(latency, latency.size)) for _ in range(10_000)])
print("bootstrap 95% CI for the median:", np.percentile(boots, [2.5, 97.5]))
```

```text
bootstrap 95% CI for the median: [100.  117.5]
```

The middle 95% of the bootstrap medians is a **percentile bootstrap** confidence interval: the typical response time is plausibly between 100 and 117.5 ms. SciPy wraps the whole thing, including the more accurate **BCa** method (its default):

```python
r = stats.bootstrap((latency,), np.median, n_resamples=10_000, method="percentile", random_state=2026)
print(r.confidence_interval)
```

**Limits:** the bootstrap can't invent information. With very small samples (under ~15) or statistics that depend on extreme values (the maximum, p99 from 50 points), it's unreliable. It assumes your observations are independent; for time series you need special variants.

#### The Permutation Test: p-Values Without a Formula

Idea: if the null hypothesis is true and the group labels don't matter, then shuffling the labels shouldn't change anything. So shuffle them many times, recompute the difference each time, and see how often a shuffled difference is as big as the real one.

```python
obs = B.mean() - A.mean()                       # supplier batteries from Section 22
pooled = np.concatenate([A, B])
count = 0
for _ in range(10_000):
    perm = rng.permutation(pooled)
    count += abs(perm[10:].mean() - perm[:10].mean()) >= abs(obs)
print("permutation p =", count / 10_000)
```

You'll get a p-value close to 0.002 (0.0021 from the script in `code/part4_inference.py`; `stats.permutation_test` gives 0.0026 with its own random draws), agreeing with Welch's t-test in Section 22 without assuming normality. Each run's exact value wobbles slightly with the random shuffles; 10,000 shuffles is plenty for p-values around 0.01 or larger.

```mermaid
flowchart LR
    D["Your data"] --> B1["Bootstrap: resample WITH replacement"]
    D --> P1["Permutation: shuffle group labels"]
    B1 --> B2["Statistic on each resample"]
    P1 --> P2["Difference on each shuffle"]
    B2 --> B3["Spread of results = confidence interval"]
    P2 --> P3["Share as extreme as observed = p-value"]
```

*Figure 11. The two resampling workhorses. The bootstrap answers "how uncertain is my estimate?"; the permutation test answers "could the group labels be irrelevant?"*

> [!TIP]
> **When in doubt, resample.** If you're unsure whether a formula's assumptions hold, run the bootstrap or permutation version alongside it. If they agree, report the familiar one with confidence. If they disagree, trust the resampling version and figure out why.

> **Try It Yourself (5 mins):** Bootstrap a 95% CI for the **mean** of the 12 latencies, using `stats.bootstrap` with `method="percentile"`, `n_resamples=10_000` and `random_state=2026`. Compare its width to the median's interval. Why is the mean's interval so much wider and so lopsided?

## Part 5: Relationships, Models and the Real World

So far you've compared groups. Most interesting questions are about relationships: does runtime depend on temperature, does failure risk rise with heat, does the fix work after you account for everything else that changed? This part covers correlation and its traps, regression, Bayesian updating, the statistics engineers use for reliability and measurement, and how to run an A/B test that doesn't fool you.

### 25. Correlation, Causation and Confounding

#### Correlation

The **Pearson correlation coefficient** $r$ measures how tightly two numeric variables cluster around a straight line, from $-1$ (perfect downhill line) through 0 (no linear relationship) to $+1$ (perfect uphill line):
$$r = \frac{\sum (x_i - \bar x)(y_i - \bar y)}{\sqrt{\sum (x_i - \bar x)^2 \sum (y_i - \bar y)^2}}$$

Ten bench tests of battery runtime at different temperatures:

```python
temp = np.array([-10, -5, 0, 5, 10, 15, 20, 25, 30, 35])            # °C
runtime = np.array([7.1, 7.9, 8.4, 9.0, 9.6, 9.9, 10.3, 10.2, 10.6, 10.4])   # hours
print(stats.pearsonr(temp, runtime))
print(stats.spearmanr(temp, runtime))
```

Pearson gives $r = 0.949$; **Spearman's** $\rho$ (the correlation of the *ranks*, which captures any steadily increasing relationship, curved or not, and resists outliers) gives 0.976. Spreadsheet: `=CORREL(A2:A11, B2:B11)`.

What $r$ doesn't tell you:

- **It only measures *linear* association.** A perfect U-shape can have $r = 0$.
- **It's not the slope.** $r = 0.95$ could mean runtime rises 0.01 h or 10 h per degree.
- **It's fragile.** One outlier can create or destroy a strong correlation. Plot first (remember Anscombe, Section 10).
- **It's not causation.** Ever.

#### Why Correlation Isn't Causation

When X and Y move together, there are always several candidate explanations:

| Explanation | Example |
| :--- | :--- |
| X causes Y | Cold reduces battery chemistry's available capacity, so runtime drops |
| Y causes X (reverse causation) | Struggling services get more monitoring dashboards, not the other way round |
| A confounder Z causes both | Ice cream sales and drownings both rise in summer (heat, swimming) |
| Selection | Among *hospitalized* patients, two unrelated diseases can look linked, because having either one gets you admitted |
| Chance | Search enough pairs of variables and some will correlate strongly by coincidence |

Section 5 introduced confounders with a diagram (Figure 1). The defense is the same as there: randomize if you can; if you can't, measure the likely confounders and adjust for them (stratification, Section 26; regression, Section 28), and stay humble about the ones you couldn't measure.

#### When Can Observational Data Suggest Causation?

The epidemiologist Austin Bradford Hill proposed a set of considerations in 1965 that are still a good checklist when experiments are impossible: a **strong** association, **consistent** across studies and settings, with the cause **preceding** the effect, a **dose–response** pattern (more exposure, more effect), a **plausible mechanism**, and agreement with experimental evidence where there is any. The link between smoking and lung cancer was established that way, without randomizing anyone to smoke.

> **Try It Yourself (4 mins):** (a) Compute Pearson's $r$ for $x$ = 1, 2, 3, 4, 5 and $y$ = 2, 4, 5, 4, 5. (b) A company finds that teams with more code reviewers ship fewer bugs. Give one causal explanation, one reverse-causation explanation, and one confounder.

### 26. Simpson's Paradox

#### The Idea

**Simpson's paradox** is when a trend that appears in every subgroup reverses (or vanishes) when the groups are combined. It's not a math error; it's what happens when a confounder is unevenly distributed across the groups you're comparing.

#### Worked Example: Two Repair Methods

A repair depot uses two methods to fix returned units. Method A is used more often on the hard cases:

| | Easy repairs | Hard repairs | All repairs |
| :--- | :--- | :--- | :--- |
| **Method A** | 90 / 100 = **90%** | 140 / 200 = **70%** | 230 / 300 = 76.7% |
| **Method B** | 255 / 300 = 85% | 39 / 60 = 65% | 294 / 360 = **81.7%** |

![Grouped bar chart of repair success rates. Method A beats Method B for easy repairs, 90 to 85 percent, and for hard repairs, 70 to 65 percent, but Method B beats Method A overall, 82 to 77 percent](figures/fig07_simpson.svg)

*Figure 12. Simpson's paradox. Method A wins in every category and loses overall, because it handles most of the hard cases.*

Method A is better for easy repairs *and* better for hard repairs, but worse overall. Why? Two-thirds of A's jobs are hard (success rates around 70%), while five-sixths of B's are easy (success rates around 85%). The overall numbers are mostly comparing case difficulty, not methods.

#### Which Answer Is Right?

Here, the stratified comparison: case difficulty affects both which method gets used and the outcome, so it's a confounder, and you should compare within strata. In general the answer depends on the causal story. If the "subgroup" variable were instead *caused by* the treatment (a mediator), splitting on it could mislead you in the other direction. The data alone can't tell you which; you need to know how the process works. That's a recurring theme: statistics needs domain knowledge.

#### Famous Cases

- **UC Berkeley graduate admissions, fall 1973.** Overall, about 44% of male applicants and 35% of female applicants were admitted. A 1975 analysis in *Science* by Bickel, Hammel and O'Connell found that within departments there was little sign of bias against women; women had applied disproportionately to the most competitive departments.
- **Medical treatments compared across mixed patient groups**, where the sicker patients get the more aggressive treatment, are the classic setting. Part 6 has an engineering version: new firmware went first to newer hardware.

> **Try It Yourself (5 mins):** Support team X resolves 45 of 50 simple tickets and 75 of 250 complex ones. Team Y resolves 170 of 200 simple tickets and 25 of 100 complex ones. Compute each team's rate for simple, complex and all tickets. Which team is better, and what would you tell a manager who only looked at the overall numbers?

### 27. Linear Regression

#### The Idea

Correlation says "these move together." **Regression** says "here's the line that best predicts Y from X, and here's how wrong it is." The simple linear model:
$$y = \beta_0 + \beta_1 x + \varepsilon$$
$\beta_1$ is the slope (change in $y$ per unit of $x$), $\beta_0$ the intercept, and $\varepsilon$ the error: everything the line doesn't explain.

**Least squares** picks the line that makes the sum of squared vertical distances from the points (the **residuals**) as small as possible. The method goes back to Legendre and Gauss; the name "regression" comes from Galton's observation that children of very tall parents tend to be tall, but less extremely so, "regressing" toward the average.

```python
fit = stats.linregress(temp, runtime)
print(f"slope={fit.slope:.4f} h/°C  intercept={fit.intercept:.3f}  R^2={fit.rvalue**2:.3f}  slope SE={fit.stderr:.4f}")
```

```text
slope=0.0749 h/°C  intercept=8.404  R^2=0.901  slope SE=0.0088
```

Each extra degree adds about 0.075 h (4.5 minutes) of runtime; the line predicts 8.40 h at 0 °C. Spreadsheet: `=SLOPE(B2:B11, A2:A11)`, `=INTERCEPT(...)`, `=RSQ(...)`, or `=LINEST(B2:B11, A2:A11, TRUE, TRUE)` for the full table with standard errors.

#### $R^2$: How Much Is Explained

$R^2$ is the fraction of the variation in $y$ that the model accounts for: 0.901 means the line explains about 90% of the run-to-run differences in runtime. For simple regression, $R^2 = r^2$. A high $R^2$ doesn't mean the model is right, and a low one doesn't mean it's useless (a small, real effect in noisy data can matter a lot).

#### Always Look at the Residuals

![Left: battery runtime against temperature with a straight fitted line. Right: the residuals against temperature, which form an arch, negative at both ends and positive in the middle](figures/fig08_regression.svg)

*Figure 13. A good-looking fit with a telltale residual pattern. The residuals (right) arch: negative at both ends, positive in the middle. The real relationship curves, flattening out above about 25 °C.*

The residuals here are $-0.55, -0.13, 0.00, 0.22, 0.45, 0.37, 0.40, -0.08, -0.05, -0.63$: a clear arch. The straight line is systematically wrong at the extremes, exactly where you'd most want to trust it. Adding a squared term (`runtime ~ temp + I(temp**2)` in statsmodels, Section 28) lifts $R^2$ to 0.993 and flattens the residuals.

#### The Assumptions (LINE)

For the standard errors, CIs and p-values to be trustworthy:

- **L**inear: the relationship is actually a straight line (check the residual plot for curves).
- **I**ndependent errors: one point's error tells you nothing about the next (watch for time series and repeated measurements on the same unit).
- **N**ormal errors: residuals roughly normal (matters most for small samples and prediction intervals).
- **E**qual variance: the residuals' spread doesn't fan out as $x$ grows (if it does, try a log transform).

#### Don't Extrapolate

The line predicts 9.3 h at 12 °C, inside the tested range: reasonable. It predicts 12.9 h at 60 °C, far outside it, where the real curve is flattening and the battery's protection circuit may shut it off entirely. **A regression describes the data you have; outside that range, it's a guess wearing a lab coat.**

#### Regression to the Mean

Galton's original observation is worth knowing on its own, because it fools people constantly. Whenever a measurement has a random component, extreme values tend to be followed by less extreme ones. The servers with the worst error rates last week will, on average, look better this week even if you do nothing, so "we put the worst five on a fix plan and they improved" proves little without a comparison group.

> **Try It Yourself (5 mins):** Fit a line to $x$ = 1, 2, 3, 4, 5 and $y$ = 2.1, 3.9, 6.2, 7.8, 10.1. Report the slope, intercept and $R^2$, and predict $y$ at $x = 6$. Would you trust a prediction at $x = 50$?

### 28. Multiple and Logistic Regression

#### Multiple Regression: Several Predictors at Once

Real outcomes depend on more than one thing. **Multiple regression** fits
$$y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots + \varepsilon$$
and each coefficient is the effect of that variable **holding the others fixed**. That's how regression adjusts for confounders: if you include the confounder as a predictor, the coefficient on your variable of interest is estimated "at the same level" of the confounder.

statsmodels' formula interface reads like the equation. Here, 200 simulated runtime tests vary both temperature and display brightness (1–5); the full script is `code/part5_models.py`:

```python
import statsmodels.formula.api as smf
mfit = smf.ols("runtime ~ temp + brightness", data=d).fit()
print(mfit.params.round(3))
print(mfit.conf_int().round(3))
```

```text
Intercept     9.086
temp          0.059
brightness   -0.486
```

Each degree adds about 0.059 h (95% CI 0.055 to 0.063) at a fixed brightness; each brightness step costs about 0.49 h (95% CI 0.45 to 0.52) at a fixed temperature. $R^2 = 0.885$. (The data was simulated with true values 0.06 and $-0.45$; the estimates are close but not exact, which is sampling error doing its job.) `mfit.summary()` prints the full table: coefficients, standard errors, t-statistics, p-values and CIs.

Categorical predictors work too: `"runtime ~ temp + C(supplier)"` gives each supplier its own offset relative to a baseline, which is how ANOVA (Section 23) becomes a special case of regression.

**Watch for:**

- **Multicollinearity:** if two predictors are highly correlated (temperature in °C and in °F, or "age" and "years of experience"), the model can't separate their effects, and their coefficients become unstable with huge standard errors.
- **Overfitting:** with many predictors and little data, the model fits noise. A rule of thumb is at least 10–20 observations per predictor. **Adjusted $R^2$** penalizes extra predictors; better still, test predictions on data the model hasn't seen.
- **"Controlling for" only works for what you measured.** Unmeasured confounders still bite.

#### Logistic Regression: Predicting a Yes/No

When the outcome is binary (failed or not, converted or not), a straight line can predict probabilities below 0 or above 1. **Logistic regression** models the **log-odds** instead:
$$\log\frac{p}{1-p} = \beta_0 + \beta_1 x$$
Exponentiating a coefficient gives an **odds ratio**: how the odds multiply for each one-unit increase in $x$.

Two hundred simulated units stress-tested at temperatures from 20 to 70 °C, 47 of which failed:

```python
lfit = smf.logit("failed ~ temp_hot", data=d).fit(disp=0)
print(np.exp(lfit.params["temp_hot"]))        # odds ratio per +1 °C
```

The odds ratio is 1.172 per degree, so the odds of failure multiply by about 4.9 for every 10 °C. The model predicts a 4% failure probability at 40 °C and about 50% at 60 °C. Odds ratios are easy to misread as risk ratios; when an outcome is common they differ a lot, so translate into predicted probabilities at a few meaningful values, as above.

Engineers have a sobering reason to know this tool. The night before the 1986 *Challenger* launch, engineers and managers discussed whether cold affected the O-ring seals. A later statistical analysis (Dalal, Fowlkes and Hoadley, 1989) fitted a logistic model of O-ring damage against launch temperature using all prior flights, including those with no damage, and found that the forecast temperature was far colder than any previous launch, with a substantial predicted risk. Looking only at the flights that *had* problems, as was done that night, hid the pattern.

#### Beyond: Poisson Regression

For counts (lockups per device, errors per hour) the natural model is **Poisson regression**, which models the log of the rate, with an **offset** for exposure time. Coefficients exponentiate into **rate ratios**. Part 6 uses exactly that.

> **Try It Yourself (4 mins):** (a) Using the rounded coefficients above, predict runtime at 20 °C and brightness 3. (b) The logistic model's temperature coefficient is 0.1589. By what factor do the odds of failure multiply for a 5 °C increase?

### 29. Bayesian Thinking: Priors and Posteriors

#### The Idea

Section 13 used Bayes' theorem on events. The same idea works on *parameters*: instead of a single unknown true value, you hold a probability distribution over the possible values and update it as data arrives.
$$\text{posterior} \propto \text{likelihood} \times \text{prior}$$

- The **prior** is what you believe before this data (from past experience, physics, or deliberate vagueness).
- The **likelihood** is how probable the observed data is for each possible parameter value.
- The **posterior** is what you believe afterward: a full distribution, from which you can read a best estimate, a **credible interval**, and direct probability statements like "there's a 91% chance the pass rate exceeds 85%."

That last kind of statement is what most people *think* a p-value or confidence interval gives them. Bayesian methods give it directly, at the cost of having to state a prior.

#### Worked Example: A New Supplier's Pass Rate

A new supplier sends 20 sample boards; 18 pass inspection. What's the pass rate $p$?

For yes/no data there's a beautifully simple Bayesian model. Use a **Beta** distribution as the prior: $\text{Beta}(a, b)$ acts like having already seen $a$ passes and $b$ failures. After $k$ passes in $n$ trials, the posterior is
$$\text{Beta}(a + k,\ b + n - k)$$
No integrals, just addition. (When the prior and posterior come from the same family like this, the prior is called **conjugate**.)

```python
from scipy import stats
for a, b in [(1, 1), (45, 5)]:
    post = stats.beta(a + 18, b + 2)
    print(a, b, round(post.mean(), 3), post.ppf([0.025, 0.975]).round(3), round(post.sf(0.85), 3))
```

| Prior | Posterior | Mean | 95% credible interval | $P(p > 0.85)$ |
| :--- | :--- | ---: | :--- | ---: |
| Flat, Beta(1, 1): "no idea" | Beta(19, 3) | 0.864 | 0.696 to 0.970 | 0.630 |
| Informed, Beta(45, 5): "suppliers usually pass about 90%" | Beta(63, 7) | 0.900 | 0.820 to 0.958 | 0.909 |

![Four curves over the pass rate from 0 to 1: a flat dashed prior, a broad posterior peaking near 0.86, a dashed informed prior peaking near 0.9, and a narrower posterior near 0.9](figures/fig09_beta.svg)

*Figure 14. Updating beliefs. With a flat prior, 18 of 20 gives a broad posterior; with an informed prior based on past suppliers, the same data gives a tighter one.*

For comparison, the frequentist exact 95% CI for 18 of 20 is 0.683 to 0.988, very close to the flat-prior credible interval. That's typical: with a vague prior and enough data, Bayesian and frequentist answers agree closely in number while differing in interpretation.

#### The Prior: Feature or Bug?

The prior is the most criticized part of Bayesian analysis and the most useful. It lets you include real knowledge (most suppliers pass about 90%), and with little data it keeps estimates sensible (one pass out of one doesn't mean a 100% pass rate). The guardrails:

- **State your prior and why.** Show a sensitivity check: does the conclusion survive a vaguer prior?
- **With lots of data, the prior washes out.** 900 passes in 1,000 overwhelms either prior above.
- **Don't choose the prior after seeing the data** to get the answer you want. That's the Bayesian version of p-hacking.

#### Where to Go From Here

For models beyond conjugate pairs, Bayesian computation uses simulation methods (Markov chain Monte Carlo) through tools like Stan and PyMC. *Think Bayes* and *Statistical Rethinking* (Appendix C) are excellent next steps. Bayesian reasoning is also at the heart of how many machine learning models handle uncertainty; *The "Pro Enough" Guide to Building LLMs* shows probability at work inside language models.

> **Try It Yourself (5 mins):** Starting from a flat Beta(1, 1) prior: (a) 9 of 10 boards pass. What's the posterior, its mean, and $P(p > 0.85)$? (b) Later, 90 of 100 pass (starting fresh from the flat prior). Same questions, plus the 95% credible interval. What changed, and why?

### 30. Reliability and Measurement

This section collects the statistics engineers use most outside of experiments: how long things last, how much to trust a measurement, and how to tell when a process has changed.

#### Failure Rates and MTBF

**Mean time between failures** (MTBF) for repairable systems (or mean time to failure, MTTF, for things you replace) is estimated as total operating time divided by the number of failures. Five failures in 12,000 device-hours gives MTBF ≈ 2,400 h.

Two things people misunderstand:

1. **MTBF is not a lifetime.** Under a constant failure rate (exponential model, Section 16), the probability of surviving *to* the MTBF is $e^{-1} \approx 37\%$. Most units fail before the "mean time." A 1,000,000-hour MTBF on a drive doesn't mean drives last 114 years; it means that in a large fleet you'll see about one failure per million drive-hours, which works out to roughly 9 failures a year per 1,000 drives running around the clock during their useful life ($1000 \times 8760 / 10^6 \approx 8.8$).
2. **Few failures means a wide interval.** With $r$ failures in time $T$, a chi-square-based interval (`code/part5_models.py`) gives a 90% CI of about 1,141 to 6,091 h for our 2,400 h estimate. Five failures can't pin a rate down tightly.

#### The Bathtub Curve

Real failure rates aren't constant over a product's life. They typically follow a **bathtub curve**: high **infant mortality** early (manufacturing defects, which burn-in testing aims to catch), a long flat **useful life** (random failures, where the exponential model fits), then rising **wear-out** (fatigue, corrosion, battery fade). The **Weibull distribution** models all three phases with one shape parameter, and it's the standard tool in reliability engineering.

#### Measurement Error

Every measurement is a true value plus error, and error comes in two flavors:

- **Random error (precision):** scatter between repeated readings. Averaging $n$ readings shrinks it by $\sqrt n$ (Section 17).
- **Systematic error (bias, accuracy):** a consistent offset, like a miscalibrated meter. Averaging doesn't touch it. Only calibration against a reference fixes it.

Five readings of a 5.000 V reference: 5.012, 5.008, 5.015, 5.010, 5.011 V. The mean is 5.0112 V with SD 0.0026 V, so the standard error is 0.0012 V. The meter is *precise* (tight scatter) but reads about 11 mV *high*. Ten thousand more readings would just pin down the wrong value more precisely.

Metrology has formal rules for combining uncertainty sources (the international *Guide to the Expression of Uncertainty in Measurement*, GUM, and NIST's guidance based on it): roughly, independent uncertainties add in quadrature, $u = \sqrt{u_1^2 + u_2^2 + \dots}$, just like the tolerance stack-up in Section 14. *The "Pro Enough" Guide to Building Lasers, Sonar & Sensing Devices* covers sensor noise and calibration in practice.

#### Control Charts: Has the Process Changed?

Walter Shewhart's insight (Section 1) was that every process has **common-cause** variation (the ordinary noise of a stable process) and occasional **special-cause** variation (something changed: a new batch of material, a worn tool, a different operator). Reacting to common-cause noise as if it were special makes things worse (endless tweaking); ignoring special causes lets defects pile up.

An **X-bar chart** plots the mean of small subgroups over time (five parts measured each hour, say), with a center line at the long-run average and **control limits** at ±3 standard errors. Points outside the limits signal a special cause.

![A control chart of 30 subgroup means of part thickness. Points wander around a center line near 100 between dashed upper and lower control limits until subgroup 23, after which several points rise above the upper limit and are marked in red](figures/fig10_control_chart.svg)

*Figure 15. An X-bar chart. Limits come from the first 20 subgroups (center 100.07 µm, limits 97.43 and 102.71 µm). A 3 µm shift was introduced at subgroup 23 in the simulation; subgroups 23, 24, 25, 29 and 30 fall above the upper limit.*

Additional run rules (the Western Electric rules, from a 1950s quality handbook, are a common set) also flag patterns inside the limits, such as eight points in a row on one side of the center line, which catch small shifts sooner. Notice that subgroups 26–28 sat inside the limits even after the shift: control charts are a trade-off between false alarms and detection speed, just like hypothesis tests.

> [!NOTE]
> **Control limits are not specification limits.** Control limits describe what the process *does*; spec limits describe what the customer *needs*. A process can be perfectly in control and still produce out-of-spec parts, or wildly out of control and still mostly in spec.

> **Try It Yourself (5 mins):** (a) A fleet logs 3 failures in 9,000 operating hours. Estimate the MTBF and, assuming a constant failure rate, the probability a unit runs 500 hours without failing. (b) Four readings of a 2.500 V reference are 2.503, 2.497, 2.501, 2.499 V. What are the mean, SD and standard error? Is there evidence of bias?

### 31. A/B Testing for Engineers

#### The Idea

An **A/B test** (an online controlled experiment) randomly splits users between the current version (control, A) and a change (variant, B), then compares an outcome like conversion rate. Because assignment is random (Section 5), a difference bigger than chance can be credited to the change. Large tech companies run many thousands of these a year; the practice is mature, and so is the list of ways to get it wrong.

#### Before the Test: Decide Everything

1. **One primary metric** (sign-up conversion), plus a few **guardrail** metrics that must not get worse (page load time, error rate, unsubscribes).
2. **The minimum detectable effect:** the smallest lift worth shipping.
3. **Sample size** from a power calculation, and therefore the **duration**.
4. **The decision rule:** "ship if the primary metric improves at $\alpha = 0.05$ and no guardrail degrades."

Write it down before launch. Then don't change it.

```python
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize
es = proportion_effectsize(0.046, 0.040)
print(NormalIndPower().solve_power(effect_size=es, alpha=0.05, power=0.8))
```

To detect a lift from 4.0% to 4.6% (a 15% relative improvement) with 80% power needs about **17,923 visitors per arm**. To detect 4.0% to 4.4% needs about 39,455. Small lifts on small base rates need big traffic, which is why low-traffic sites can only detect large effects.

#### Peeking: The Most Common Way to Fool Yourself

You check the dashboard every day and stop as soon as $p < 0.05$. It feels harmless. It isn't: each look is another chance for noise to cross the line, and you stop on the lucky one.

The script `code/part5_models.py` simulates 2,000 **A/A tests** (both arms identical, 4% conversion, so every "win" is false) with 20 looks each:

```text
A/A false positive rate: peeking 20 times = 0.238, single final look = 0.048
```

Peeking turned a 5% false-positive rate into about 24%. Roughly one in four "winning" changes would be pure noise.

![Twenty-five p-value traces from simulated tests with no real difference, plotted over 20 looks on a log scale. Most stay above a dashed line at 0.05, but six dip below it at some point and are drawn in red](figures/fig11_peeking.svg)

*Figure 16. P-values wander. In 25 simulated A/A tests (no real difference), six dipped below 0.05 at some look. Stop at the first dip and you've "found" an effect that isn't there.*

If you genuinely need to monitor and stop early (for safety, or because a change is clearly broken), use methods designed for it: **group sequential designs** with pre-planned looks and stricter thresholds, or **always-valid** sequential tests that many experimentation platforms now offer. Otherwise: fix the sample size, wait, look once.

#### Multiple Comparisons

Test 20 metrics at $\alpha = 0.05$ when nothing changed, and the chance at least one comes up "significant" is $1 - 0.95^{20} \approx 64\%$. The same applies to slicing results by country, browser, device and day of week until something lights up. Defenses:

- **Pre-register one primary metric** and treat the rest as exploratory.
- **Correct for multiplicity:** Bonferroni (use $\alpha / m$, here $0.05/20 = 0.0025$) is simple and conservative; the Benjamini–Hochberg procedure controls the **false discovery rate** and is less strict (`statsmodels.stats.multitest.multipletests`).
- **Replicate** surprising segment results in a new test before acting on them.

#### Other Traps

- **Sample ratio mismatch (SRM):** you planned 50/50 but got 52/48. A chi-square test on the arm counts catches it; a significant SRM means something in assignment or logging is broken, and the results can't be trusted until it's fixed.
- **Novelty and learning effects:** users click a new button because it's new; the effect fades in two weeks. Run for at least one or two full weekly cycles.
- **The winner's curse:** among tests that cleared the significance bar, the measured lifts are biased upward (the lucky ones crossed the line). Expect real-world gains a bit smaller than the test showed.
- **Interference:** if treated users affect control users (social features, shared inventory, marketplaces), simple randomization by user breaks down.

> **Try It Yourself (4 mins):** (a) Your sign-up page converts at 10%. How many visitors per arm do you need to detect a lift to 11% with 80% power at $\alpha = 0.05$? (b) You test 10 metrics with no real effect at $\alpha = 0.05$. What's the probability at least one is "significant," and what's the Bonferroni threshold?

## Part 6: The Running Project: "Did the Firmware Fix It?"

Time to use everything at once. This part follows a small, fictional hardware startup through one realistic question from start to finish, with all the messiness left in. Every number comes from two scripts in the repository: `code/make_data.py` simulates the data with fixed random seeds (so you get exactly the same files), and `code/scenario.py` runs the analysis. Run them from the `code/` folder:

```bash
cd code
uv run --no-project --with numpy --with scipy --with pandas --with statsmodels python make_data.py
uv run --no-project --with numpy --with scipy --with pandas --with statsmodels python scenario.py
```

Because the data is simulated, we know the true answer, which real life never tells you. Keep your guess in mind as you go; the reveal is in Section 38.

### 32. The Question and the Data

#### The Team and the Problem

Six people build **Pip**, a battery-powered air-quality sensor that customers mount on a wall and forget about. Over the past quarter, support tickets have been dominated by one complaint: the device sometimes **locks up** and stops reporting until someone pulls the battery. Each lockup is a support ticket, an annoyed customer, and occasionally a return.

**Priya**, the firmware lead, tracked the bug to a race condition in the radio driver and shipped **firmware 3.2** with a fix. **Jordan**, who runs operations and the telemetry pipeline, needs to tell the CEO whether the fix worked before the company commits to pushing 3.2 to every device and announcing it to customers. Meanwhile **Alex**, who runs the website, has an unrelated question: does the new sign-up page convert better than the old one? We'll pick up Alex's A/B test in Section 37.

#### Sharpening the Question

"Did the firmware fix it?" is too vague to answer. Jordan rewrites it as something data can address:

> **Primary question:** Among active devices in the past 90 days, is the **lockup rate per device-day** lower on firmware 3.2 than on 3.1, and by how much, after accounting for other differences between the devices?

Every word earns its place. "Rate per device-day" because devices were observed for different lengths of time. "By how much" because a yes/no isn't enough to decide anything. "After accounting for other differences" because, as Jordan already suspects, the rollout wasn't random.

#### How the Data Was Made

The fleet has 2,400 active devices. Priya's team rolled 3.2 out in stages over the quarter: it went first to devices on **hardware revision C**, the newer board, because its bootloader made over-the-air updates safer. Older **rev B** boards got it later, and many are still on 3.1. That's an observational study with a known risk of confounding (Section 5): rev C boards might lock up less anyway.

```mermaid
flowchart LR
    Q["Question: lockups per device-day, 3.2 vs 3.1"] --> D["Telemetry export (fleet.csv)"]
    D --> C["Section 33: clean and explore"]
    C --> E["Section 34: estimate rates with CIs"]
    E --> T["Section 35: test, look for confounders"]
    T --> M["Section 36: Poisson regression"]
    M --> W["Section 38: one-page conclusion"]
```

*Figure 17. The analysis plan Jordan writes down before touching the numbers.*

#### The Data Dictionary

Jordan's telemetry export, `data/fleet.csv`, has one row per device:

| Column | Type | Meaning |
| :--- | :--- | :--- |
| `device_id` | text (ID) | Serial number, `PIP-00001` to `PIP-02400` |
| `hw_rev` | categorical | Board revision, `B` (older) or `C` (newer) |
| `firmware` | categorical | `3.1` or `3.2` for the whole window (version strings, not numbers) |
| `region` | categorical | `north`, `central` or `south` |
| `avg_temp_c` | continuous | Average indoor temperature reported by the device, °C |
| `days_observed` | discrete | Days the device was active in the 90-day window (30–90) |
| `lockups` | discrete count | Lockups detected in that time |

Writing this down before analysis is boring and essential: it's where you notice that `firmware` must be read as text and that `days_observed` varies, which shapes everything that follows.

> **Try It Yourself (5 mins):** Before reading on, write down (a) the one number you'd most like to report to the CEO, (b) two things about how this data was collected that could make a naive comparison misleading, and (c) what result would convince you the fix did *not* work.

### 33. Explore First: Clean, Summarize, Plot

#### Load It Properly

```python
import pandas as pd
raw = pd.read_csv("data/fleet.csv", dtype={"firmware": str})
print("rows:", len(raw), " unique devices:", raw.device_id.nunique())
print("exact duplicate rows:", raw.duplicated().sum())
print(raw.describe().round(2))
```

```text
rows: 2403  unique devices: 2400
exact duplicate rows: 3
       avg_temp_c  days_observed  lockups
count     2403.00        2403.00  2403.00
mean        19.94          59.70     0.18
std          6.15          17.63     0.43
min          6.80          30.00     0.00
25%         15.20          44.00     0.00
50%         19.60          59.00     0.00
75%         24.20          75.00     0.00
max         83.10          90.00     3.00
```

Three problems surface in thirty seconds:

1. **2,403 rows but 2,400 devices.** Three rows were uploaded twice (exact duplicates). Drop them, or those devices count double.
2. **A maximum indoor temperature of 83.1 °C.** Nobody's living room is that hot. Six readings are above 40 °C: 63.9, 64.6, 65.5, 69.8, 79.2 and 83.1, while the next hottest is 35.7. These look like Fahrenheit. Converted, they land at 17.7 to 28.4 °C, right in the normal range. Jordan checks with Priya: devices on one older app version reported °F. Mystery solved; convert them.
3. **The `dtype={"firmware": str}`** isn't decoration. Without it, pandas reads `3.1` and `3.2` as floats, `describe()` cheerfully reports a "mean firmware" of 3.15, and grouping can bite you later (try `pd.read_csv("data/fleet.csv").firmware.mean()` to see it).

```python
fleet = raw.drop_duplicates().copy()
hot = fleet.avg_temp_c > 40
fleet.loc[hot, "avg_temp_c"] = ((fleet.loc[hot, "avg_temp_c"] - 32) * 5 / 9).round(1)
```

> [!IMPORTANT]
> **Log every cleaning step.** "Removed 3 exact duplicate rows; converted 6 temperatures recorded in °F" goes in the write-up. Cleaning is part of the analysis, and a reader should be able to reproduce it.

#### Summarize

Lockups are rare and lumpy: 2,021 devices had none, 341 had one, 33 had two and 5 had three. That's what Poisson-like counts look like (Section 15).

Now the comparison, done two ways:

```python
g = fleet.groupby("firmware").agg(devices=("device_id", "size"), lockups=("lockups", "sum"),
                                   device_days=("days_observed", "sum"))
g["per_device"] = g.lockups / g.devices
g["per_1000_dd"] = 1000 * g.lockups / g.device_days
```

| Firmware | Devices | Lockups | Device-days | Per device | Per 1,000 device-days |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 3.1 | 1,135 | 253 | 67,258 | 0.223 | 3.76 |
| 3.2 | 1,265 | 169 | 76,029 | 0.134 | 2.22 |

**Why per device-day?** A device watched for 90 days has three times the chance to lock up as one watched for 30. "Lockups per device" quietly mixes exposure into the comparison. Here the average observation time happens to be similar in both groups (59 vs. 60 days), so both columns tell the same story, but Jordan uses the rate per device-day regardless, because next quarter's comparison might not be so lucky. Choosing the right denominator is the first item in Section 40 for a reason.

A plot of rates by hardware revision is already nagging at Jordan. Rev B devices lock up at 3.81 per 1,000 device-days; rev C at 1.88. The newer board is roughly twice as reliable, and it's also the board that mostly got 3.2 first. Section 35 comes back to that.

> **Try It Yourself (5 mins):** Run `scenario.py`, then compute the lockup rate per 1,000 device-days for each **region** from `data/fleet_clean.csv`. Which region is worst? Given what you know about temperature in the true model, does the ranking make sense?

### 34. Estimate: Rates with Confidence Intervals

#### Each Rate with Its Uncertainty

A count of events over an exposure is a Poisson rate (Section 15), and it has an exact confidence interval based on the chi-square distribution (the function `poisson_rate_ci` in `scenario.py` does it in four lines):

```text
fw 3.1: 253 lockups / 67258 device-days = 3.76 per 1000 dd, 95% CI (3.31, 4.25)
fw 3.2: 169 lockups / 76029 device-days = 2.22 per 1000 dd, 95% CI (1.90, 2.58)
```

The intervals don't overlap, which is a strong hint (though not a formal test) that the rates differ.

#### The Comparison as a Ratio

For rates, the natural comparison is a **rate ratio**: 3.2's rate divided by 3.1's.
$$\mathrm{RR} = \frac{2.223}{3.762} = 0.591$$
On the log scale the rate ratio is approximately normal with standard error $\sqrt{1/k_1 + 1/k_0}$ (where $k_1$ and $k_0$ are the two lockup counts), which gives a 95% CI:

```text
naive rate ratio 3.2/3.1 = 0.591  (=> 41% fewer)
naive RR 95% CI = [0.486 0.718]
```

Taken at face value: devices on 3.2 lock up about 41% less often (somewhere between 28% and 51% less).

#### What It Would Mean

Effect sizes land better in units people feel. At 3.1's rate, a fleet of 10,000 devices would see about 13,730 lockups a year; at 3.2's rate, about 8,113. If each lockup costs a support ticket, that's a number the CEO can weigh against the cost of the rollout.

Jordan writes the word **naive** next to every number in this section, on purpose. These estimates compare *devices that happen to run 3.2* with *devices that happen to run 3.1*, and the two groups weren't formed by a coin flip.

> **Try It Yourself (4 mins):** Compute the lockup rate per 1,000 device-days and its exact 95% CI for **rev C** devices (all firmware together). Use `poisson_rate_ci` from `scenario.py`.

### 35. Test: Is It Real? And Is It the Firmware?

#### The Formal Test

Two Poisson rates can be compared with a score test (statsmodels' `test_poisson_2indep`):

```text
Poisson two-sample test (naive): z=-5.357 p=8.48e-08
```

As a sanity check that doesn't lean on the Poisson assumptions, a permutation test (Section 24) shuffles the firmware labels across devices 10,000 times and recomputes the rate ratio. Not one shuffle produced a ratio as low as 0.591 (so $p < 0.0001$). Whatever is going on, it isn't chance.

That's the easy part. Statistical significance tells you the difference is real; it says nothing about *why*.

#### Looking for the Confounder

What else differs between the 3.2 and 3.1 groups? Jordan checks each variable that could plausibly affect lockups:

```text
crosstab firmware x hw_rev:
firmware   3.1   3.2   All
hw_rev
B          887   446  1333
C          248   819  1067
All       1135  1265  2400
```

There it is. **77% of rev C devices run 3.2, but only 33% of rev B devices do.** And rev C locks up about half as often regardless of firmware. The 3.2 group is loaded with the more reliable hardware, so some of its advantage belongs to the board, not the code.

Temperature and region, by contrast, are balanced: the 3.1 and 3.2 groups average 19.9 °C and 19.8 °C, and every region has 52–54% of devices on 3.2. They affect lockups but not who got the update, so they aren't confounders here (they'll still be useful for precision in Section 36).

#### Stratify: Compare Like with Like

The simplest fix is to compare firmware *within* each hardware revision:

| Hardware | Firmware | Devices | Lockups | Per 1,000 device-days | Rate ratio (3.2 / 3.1) |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Rev B | 3.1 | 887 | 217 | 4.17 | |
| Rev B | 3.2 | 446 | 84 | 3.13 | **0.751** |
| Rev C | 3.1 | 248 | 36 | 2.37 | |
| Rev C | 3.2 | 819 | 85 | 1.73 | **0.728** |

![Dot plot with confidence intervals of lockups per 1,000 device-days for firmware 3.1 and 3.2. Across all devices the gap is large, about 3.8 versus 2.2; within rev B only and within rev C only the gap is smaller, and rev C rates are lower overall](figures/fig12_scenario_rates.svg)

*Figure 18. Lockup rates with 95% CIs. The all-devices comparison overstates the firmware's benefit because 3.2 is concentrated on the more reliable rev C boards. Within each hardware revision, 3.2 still wins, by about 25%.*

Within both revisions, 3.2 cuts the lockup rate by roughly 25%, not 41%. This is Section 26's lesson in a milder form: no full reversal, but a confounder inflating the headline. The fix is real; it's just smaller than it first looked.

> [!TIP]
> **Make a crosstab of the treatment against every plausible confounder.** It takes a minute, and it's the fastest way to discover that your "treatment group" differs in some way you didn't intend.

> **Try It Yourself (5 mins):** Stratify by **region** instead of hardware revision and compute the 3.2/3.1 rate ratio within each region. Do the region-specific ratios get closer to 0.75, or stay near the naive 0.59? What does that tell you about whether region was the confounder?

### 36. Model: Poisson Regression

#### Why a Model

Stratifying works with one confounder. With several (hardware and temperature, plus whatever comes next quarter), the strata multiply and thin out. Regression adjusts for several variables at once (Section 28). For counts with varying exposure, the right tool is **Poisson regression with an offset**:
$$\log(\text{expected lockups}_i) = \log(\text{days}_i) + \beta_0 + \beta_1\,\text{new\_fw}_i + \beta_2\,\text{rev\_c}_i + \beta_3\,(\text{temp}_i - 20)$$

The $\log(\text{days})$ term, the **offset**, is the regression version of "divide by device-days": it turns the model into one for the *rate*. Each $e^{\beta}$ is a rate ratio. Centering temperature at 20 °C makes the intercept mean "a typical indoor device."

```python
import numpy as np
import statsmodels.api as sm
import statsmodels.formula.api as smf

fleet["new_fw"] = (fleet.firmware == "3.2").astype(int)
fleet["rev_c"] = (fleet.hw_rev == "C").astype(int)
fleet["temp20"] = fleet.avg_temp_c - 20
m2 = smf.glm("lockups ~ new_fw + rev_c + temp20", data=fleet,
             family=sm.families.Poisson(), offset=np.log(fleet.days_observed)).fit()
print(np.exp(m2.params), np.exp(m2.conf_int()))
```

| Term | Rate ratio | 95% CI | p-value |
| :--- | ---: | :--- | ---: |
| Firmware 3.2 (vs. 3.1) | **0.752** | 0.608 to 0.931 | 0.0087 |
| Hardware rev C (vs. B) | 0.553 | 0.439 to 0.696 | < 0.0001 |
| Temperature, per +1 °C | 1.036 | 1.019 to 1.054 | < 0.0001 |

For comparison, the firmware-only model gives 0.591 (0.486 to 0.718), the naive number from Section 34. Adding hardware revision moves the firmware estimate to about 0.75: **3.2 cuts lockups by about 25% (95% CI 7% to 39%)**, holding hardware and temperature fixed. Hardware rev C independently cuts them by about 45%, and each extra degree of warmth adds about 3.6%.

Notice the honest cost of adjusting: the interval got wider. Separating firmware from hardware uses up information, because the two are tangled together in the data.

#### Checking the Model

- **Overdispersion.** A Poisson model assumes variance = mean. The Pearson $\chi^2$ divided by its degrees of freedom is 1.05; anything near 1 is fine. (Values well above 1 would mean the CIs are too narrow; the fix is a negative binomial model.) As a cross-check, a negative binomial fit gives the same firmware rate ratio, 0.752.
- **Interaction.** Does 3.2 help rev B and rev C equally? Adding a `new_fw:rev_c` interaction term gives $p = 0.85$: no evidence the effect differs by board, consistent with the stratified ratios (0.751 and 0.728).
- **What's not in the model.** Anything Jordan didn't measure: usage patterns, Wi-Fi quality, install date. Because the rollout order was decided by hardware revision (which is in the model) rather than by, say, which customers complained most, the remaining confounding risk is modest. Not zero.

#### In Human Units

For a typical rev B device at 20 °C, the model predicts about 1.51 lockups a year on 3.1 and 1.13 on 3.2. That's the number for the support team's planning spreadsheet.

> **Try It Yourself (5 mins):** Refit the model **without** the temperature term (`lockups ~ new_fw + rev_c`). How much does the firmware rate ratio and its CI change? Explain why leaving out temperature barely matters here, while leaving out hardware revision mattered a lot.

### 37. The Website A/B Test

#### Alex's Question

Alex redesigned the sign-up page with a "set up in two minutes" walkthrough. Unlike the firmware rollout, Alex *can* randomize: each visitor is assigned to the old page (control) or the new one (variant) by a coin flip in the web server. Before launch, Alex writes down the plan:

- **Primary metric:** sign-up conversion (visitor creates an account).
- **Minimum effect worth detecting:** 4.0% to 4.6% (a 15% relative lift).
- **Sample size:** 17,923 visitors per arm for 80% power at $\alpha = 0.05$ (Section 31). At about 1,300 visitors a day, that's four weeks.
- **Decision rule:** analyze once, after 28 days. Ship if the variant is significantly better.

#### First, Check the Plumbing

```text
visitors per arm: {'variant': 18414, 'control': 18287}
sample ratio mismatch check: chi2=0.439 p=0.507
```

The split is close to 50/50, and a chi-square test finds nothing suspicious. If this had come back with a tiny p-value, Alex would stop and debug the assignment before looking at a single conversion.

#### The Result

| Arm | Sign-ups | Visitors | Conversion |
| :--- | ---: | ---: | ---: |
| Control (old page) | 725 | 18,287 | 3.96% |
| Variant (new page) | 880 | 18,414 | 4.78% |

```python
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep
z, p = proportions_ztest([880, 725], [18414, 18287])
lo, hi = confint_proportions_2indep(880, 18414, 725, 18287, method="newcomb")
```

```text
two-proportion z (variant vs control) = 3.815, p = 0.0001
difference = 0.81 points, 95% CI (0.40, 1.23) points
relative lift = 20.5%
```

The new page converts better: about 0.8 percentage points (95% CI 0.4 to 1.2), or roughly 10% to 31% in relative terms. Alex ships it.

#### The Temptation Alex Resisted

The daily p-value first dipped below 0.05 on **day 7**. Stopping then would have *happened* to give the right answer this time, because the effect is real. But Alex couldn't have known that on day 7, and Section 31 showed that stop-at-first-significance roughly quintuples the false-positive rate. On day 8 the estimate was a 22% lift with a 95% CI running from almost nothing (0.06 points) to 1.6 points: technically significant, practically vague. Waiting bought a much more useful answer.

#### The Winner's Curse, Gently

The measured lift (20.5%) is higher than the 15% Alex planned around. Maybe the page is better than hoped; maybe this test got a lucky draw. The CI includes 15%. Alex's write-up reports the interval, not just the point estimate, and plans to watch the conversion rate for a month after launch to see where it settles.

> **Try It Yourself (5 mins):** Using `data/abtest.csv`, compute the conversion rates, the two-proportion p-value and the 95% CI for the difference using only the first 8 days. Compare the CI's width with the full 28-day result. Why is "it was significant on day 8" not enough reason to stop?

### 38. The One-Page Conclusion

The last step is the one most analyses skip: a short, honest write-up that a busy person can act on. Here's Jordan's.

---

**Firmware 3.2 and device lockups: findings (Q4 fleet data)**

**Bottom line:** Firmware 3.2 reduces lockups by an estimated **25%** (95% CI 7% to 39%), after accounting for hardware revision and temperature. Recommend rolling 3.2 out to all devices.

**What we did:** Compared lockup rates per device-day for 2,400 active devices over 90 days (143,287 device-days, 422 lockups). Cleaned the export first: removed 3 duplicate rows and converted 6 temperatures logged in °F.

**Why not the bigger number:** A simple comparison shows 41% fewer lockups on 3.2, but 3.2 was rolled out to the newer rev C boards first, and rev C locks up about half as often on its own. Comparing within each board revision, and in a Poisson regression adjusting for revision and temperature, the firmware's own effect is about 25%. The effect is similar on both revisions.

**What it means:** On rev B boards at typical room temperature, expected lockups drop from about 1.5 to 1.1 per device per year. Across a 10,000-device fleet, that's thousands fewer support tickets a year; the exact figure depends on the fleet's mix of revisions.

**What the data can't tell us:**

- This was not a randomized rollout. We adjusted for the differences we measured; unmeasured differences between early and late adopters could still bias the estimate.
- We can't say whether 3.2 fully fixes the radio-driver race condition; lockups continue at a lower rate, which suggests either another cause or an incomplete fix. Priya's team should review the remaining lockup logs.
- 90 days is short for a reliability conclusion; rare long-term failure modes wouldn't show up.

**Next time:** Roll out firmware to a *random* subset of devices first (a staged rollout with a coin flip). It would have removed the hardware confound entirely and made this report a page shorter.

---

Alex adds a short paragraph on the sign-up test: the new page lifted conversion from 4.0% to 4.8% (95% CI for the difference 0.4 to 1.2 points), the test ran its planned 28 days with a balanced split, and the long-run effect may be somewhat smaller than measured.

#### The Reveal

Because `make_data.py` simulated the fleet, we know the truth: firmware 3.2 was built to cut lockups by exactly **30%**, rev C by 40%, and each degree to add 4%. Jordan's adjusted estimate (25%, CI 7% to 39%) contains the truth; the naive estimate (41%, CI 28% to 51%) does not. The confounder wasn't a technicality: it was the difference between a right answer and an overconfident wrong one. And the A/B test's true lift was 4.0% to 4.6%: the measured 4.0% to 4.8% was a somewhat lucky draw, comfortably inside its interval.

> [!NOTE]
> **A good conclusion has five parts:** the answer with its uncertainty, how you got it, why it differs from the obvious number, what it means in units people care about, and what it can't tell you. Two of those five are about honesty, not math.

> **Try It Yourself (10 mins):** Write your own five-sentence conclusion for Alex's A/B test, using the same structure: bottom line with an interval, what was done, what it means for sign-ups per month at 1,300 visitors a day, what it can't tell you, and what you'd do next.

### 39. Reading a Study Critically: p-Hacking and the Replication Crisis

#### Why It Matters

Everything so far assumed an honest analyst running one pre-planned analysis. Real research (and real dashboards) involves many choices, and the incentives reward "significant" results. This section is about how that goes wrong and how to read a study, a vendor's benchmark or a colleague's slide with healthy skepticism.

#### The Replication Crisis

In 2015 a large team called the Open Science Collaboration published in *Science* their attempt to repeat 100 published psychology studies, using the original materials where possible and larger samples. Of the original studies, 97% had reported statistically significant results; only 36% of the replications did, and the replication effects were on average about half the size of the originals. Similar efforts in other fields, from cancer biology to economics, have found their own versions of the problem. In 2005, John Ioannidis had already argued in a widely read essay ("Why Most Published Research Findings Are False") that small studies, small effects, flexible analyses and the chase for significance make false findings common.

This doesn't mean science is broken or that statistics doesn't work. It means statistics used carelessly, under pressure to publish, produces a steady stream of false positives, and the field has been fixing its habits since.

#### How Good People Get Bad Results

- **p-hacking:** trying analyses until one crosses $p < 0.05$. Drop an outlier here, add a covariate there, check a different time window, split by gender, stop collecting data as soon as it's significant (that's peeking, Section 31). Each choice is defensible alone; together they make a false positive very likely.
- **The garden of forking paths:** statisticians Andrew Gelman and Eric Loken pointed out that you don't even need to consciously try many analyses. If your choices *would have been different* had the data come out differently, the p-value is already misleading.
- **HARKing** (Hypothesizing After the Results are Known): finding a pattern, then writing the paper as if you'd predicted it.
- **Publication bias (the file-drawer problem):** significant results get published; null results sit in a drawer. The published record over-represents lucky draws, and effect sizes in it are inflated (the winner's curse again, Section 31).
- **Underpowered studies:** small samples can only reach significance when they overestimate the effect, so the significant ones are systematically exaggerated (Section 21).

#### The Fixes (Which Also Work at Work)

- **Pre-registration:** write the hypothesis, primary outcome, sample size and analysis plan down, with a timestamp, *before* collecting data (public registries like OSF and ClinicalTrials.gov exist for this). Your A/B test plan from Section 31 is a pre-registration.
- **Registered reports:** some journals accept papers based on the plan, before results exist, so a null result is published just the same.
- **Report everything:** all outcomes measured, all analyses run, all exclusions. Effect sizes and CIs, not just p-values.
- **Replicate before you bet big.** A surprising result from one test is a hypothesis, not a fact.
- **Stricter thresholds for discovery claims:** a group of 72 researchers proposed in 2018 (Benjamin et al., *Nature Human Behaviour*) that new discoveries use $p < 0.005$ instead of 0.05; others argue for dropping thresholds entirely and reporting estimates. Either way, $p = 0.04$ from a single study is weak evidence.

#### A Checklist for Reading Any Study or Claim

| Ask | Why |
| :--- | :--- |
| Experiment or observational? | Only experiments support causal language easily (Section 5) |
| How many, and who? | Small samples, unrepresentative samples, survivors only (Section 4) |
| Compared to what? | No control group means no conclusion |
| How big is the effect, in absolute terms? | "Doubles the risk" from 1 in 100,000 to 2 in 100,000 is still tiny |
| What's the confidence interval? | A huge interval means "we don't know much yet" |
| How many things were tested? | 20 outcomes guarantee a "finding" by chance (Section 31) |
| Was the analysis planned in advance? | Pre-registered results deserve more trust |
| Has anyone replicated it? | One study is a lead, not a conclusion |
| Who funded it, and who benefits? | Not disqualifying, but a reason to look harder |
| Does the headline match the study? | Press releases routinely upgrade "associated with" to "causes" |

#### Relative vs. Absolute Risk

This one deserves its own warning because it's everywhere. "Drug X cuts heart attack risk by 50%" sounds huge. If the risk went from 2 in 1,000 to 1 in 1,000, the **absolute** reduction is 0.1 percentage points: you'd treat 1,000 people to prevent one heart attack (the **number needed to treat**). Both numbers are true; only reporting the relative one is a choice. Always ask for both. *The "Pro Enough" Guide to Logical Fallacies & Debate Strategies* has more on how statistics get spun in arguments.

> **Try It Yourself (5 mins):** A headline says "people who eat breakfast daily are 30% less likely to be overweight." Using the checklist, list four questions you'd want answered before believing that breakfast *causes* weight loss, and name two plausible confounders.

### 40. My Numbers Don't Make Sense, Now What?

The most valuable statistical skill is noticing that a result is wrong before anyone acts on it. Here's the playbook: symptoms, likely causes and fixes, roughly in the order they bite.

```mermaid
flowchart TD
    S["A number looks wrong"] --> A["Re-check the raw data: rows, duplicates, units, types"]
    A --> B["Re-check the denominator: per what?"]
    B --> C["Plot it: outliers, skew, clusters"]
    C --> D["Check the sample: how many, and who?"]
    D --> E["Check the method: right test, right SD, right interval?"]
    E --> F["Still odd? Simulate data where you know the answer and rerun"]
```

*Figure 19. The debugging order: data, denominator, picture, sample, method, simulation.*

#### The Symptom Table

| Symptom | Likely cause | Fix |
| :--- | :--- | :--- |
| A rate that's impossibly high or low | Wrong denominator (per device instead of per device-day; per order instead of per visitor) | Write the rate as "X per Y" in words; make Y the exposure |
| Overall rate isn't between the group rates you'd expect | Averaging percentages from groups of different sizes | Recompute from totals: sum of events / sum of exposure (Section 6) |
| A sudden jump on one date | Logging change, time zone shift, duplicate upload | Check row counts per day; look for exact duplicates |
| Bizarre extremes (83 °C indoors, negative durations) | Mixed units, sentinel values like `-1` or `9999`, parsing errors | Plot the distribution; check min and max of every column |
| Mean far from median | Skew or outliers | Report the median and a high percentile; investigate the outliers (Section 8) |
| A "mean" of a category or a version number | Type confusion | Set `dtype` on load; treat IDs and versions as text (Section 3) |
| Big effect, tiny sample, $p = 0.04$ | Noise plus luck; likely inflated | Wider CI says it all; replicate with a powered study (Section 21) |
| "No significant difference" from 8 units per group | Underpowered test | Report the CI; it's probably wide enough to include big effects |
| Significant only after removing outliers or adding a covariate | p-hacking temptation | Decide rules in advance; report all versions (Section 39) |
| Two CIs overlap, so "no difference"? | Misreading intervals | Overlap doesn't imply non-significance; compute a CI for the *difference* |
| Your SD disagrees with a colleague's or a spreadsheet's | Population vs. sample SD | `STDEV.S` and `ddof=1` for samples; `np.std` defaults to `ddof=0` (Section 7) |
| Error bars look too small (or huge) | SE vs. SD mix-up | Label which one; SE for "how sure is the mean," SD for "how spread are the values" |
| Results change on every run | Unseeded randomness | `np.random.default_rng(seed)` and record the seed |
| Treatment group looks amazing | Confounding or selection | Crosstab treatment vs. likely confounders; stratify or model (Sections 35–36) |
| A pattern reverses when you combine groups | Simpson's paradox | Find the lurking variable; decide the causal story first (Section 26) |
| 20 metrics, one significant | Multiple comparisons | Correct (Bonferroni or Benjamini–Hochberg) or treat as exploratory (Section 31) |
| A 95% CI "means 95% of values are inside" | Misread interval | CI is for the parameter, not individual values (Section 19) |
| Positive test means "95% sure" | Base-rate neglect | Bayes with the real prevalence (Section 13) |

#### The Five Habits That Prevent Most of It

1. **Look at the raw rows first.** `df.head()`, `df.describe()`, `df.duplicated().sum()`, the min and max of every column. Two minutes, every time.
2. **Say the denominator out loud.** "Lockups per device-day," "conversions per visitor," "defects per board." If you can't say it, you don't have a rate yet.
3. **Plot before you test.** A histogram and a scatter plot catch most data problems faster than any statistic.
4. **Write the plan before the data.** Metric, sample size, test, exclusions. Then changes are visible, not invisible.
5. **Simulate a case where you know the answer.** If your analysis can't recover a known effect from simulated data (as Part 6 did), it won't find one in real data either. This is the statistical version of a unit test.

#### A Quick Debugging Session

Jordan's first draft of the Part 6 report said "lockups fell 41%." What caught it? Not a formula: a crosstab, made because the rollout notes said "rev C first." The story behind the data (how it was collected, who got what, and when) is the best debugging tool you have. Ask for it every time.

> [!TIP]
> **When a result is surprising, assume a bug before a breakthrough.** Most surprising results are data errors, and the ones that aren't will survive a second look. Check, rerun, and only then celebrate.

> **Try It Yourself (5 mins):** A teammate reports: "Region A's error rate is 2% (10 of 500 requests) and region B's is 6% (3 of 50), so overall it's the average, 4%. B is three times worse, $p < 0.05$, so we should migrate B." Find at least three problems with that sentence, and compute the correct overall rate.

## Appendix A: The "Pro Enough" Statistics Cheat Sheet

### Describe Data

| You want | Formula / idea | Python | Spreadsheet |
| :--- | :--- | :--- | :--- |
| Mean | $\bar x = \frac1n\sum x_i$ | `np.mean(x)` | `=AVERAGE(r)` |
| Median | middle sorted value | `np.median(x)` | `=MEDIAN(r)` |
| Trimmed mean | drop ends, then average | `stats.trim_mean(x, 0.1)` | `=TRIMMEAN(r, 0.2)` |
| Sample SD | $s = \sqrt{\frac{1}{n-1}\sum(x_i-\bar x)^2}$ | `np.std(x, ddof=1)` | `=STDEV.S(r)` |
| Population SD | divide by $n$ | `np.std(x)` | `=STDEV.P(r)` |
| Percentile | value below which $k\%$ fall | `np.percentile(x, 90)` | `=PERCENTILE.INC(r, 0.9)` |
| IQR | $Q_3 - Q_1$ | `np.subtract(*np.percentile(x, [75, 25]))` | `=QUARTILE.INC(r,3)-QUARTILE.INC(r,1)` |
| Outlier fences | $Q_1 - 1.5\,\text{IQR}$, $Q_3 + 1.5\,\text{IQR}$ | compute from the above | compute from the above |
| z-score | $(x - \bar x)/s$ | `stats.zscore(x, ddof=1)` | `=STANDARDIZE(x, mean, sd)` |
| Correlation | Pearson $r$; Spearman $\rho$ | `stats.pearsonr`, `stats.spearmanr` | `=CORREL(a, b)` |
| Summary table | count, mean, SD, quartiles | `df.describe()` | pivot table |

### Probability

| Rule or fact | Formula |
| :--- | :--- |
| Complement | $P(\text{not } A) = 1 - P(A)$ |
| "At least one" in $n$ independent tries | $1 - (1-p)^n$ |
| Or | $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ |
| And (independent) | $P(A \cap B) = P(A)P(B)$ |
| Conditional | $P(A \mid B) = P(A \cap B)/P(B)$ |
| Bayes | $P(H \mid E) = \dfrac{P(E \mid H)P(H)}{P(E \mid H)P(H) + P(E \mid \neg H)P(\neg H)}$ |
| Expectation | $E[X] = \sum x\,P(X = x)$; $E[aX+b] = aE[X]+b$ |
| Variance of independent sum | $\mathrm{Var}(X+Y) = \mathrm{Var}(X) + \mathrm{Var}(Y)$ |
| SD of a mean | $\sigma/\sqrt n$ |

### Distributions

| Distribution | Use for | Mean, variance | SciPy | Spreadsheet |
| :--- | :--- | :--- | :--- | :--- |
| Binomial $(n, p)$ | successes in $n$ tries | $np$, $np(1-p)$ | `stats.binom(n, p)` | `=BINOM.DIST(k,n,p,cum)` |
| Poisson $(\lambda)$ | events per interval | $\lambda$, $\lambda$ | `stats.poisson(lam)` | `=POISSON.DIST(k,lam,cum)` |
| Normal $(\mu, \sigma)$ | sums, averages, errors | $\mu$, $\sigma^2$ | `stats.norm(mu, sd)` | `=NORM.DIST(x,mu,sd,TRUE)` |
| Exponential (mean $\theta$) | waiting time, random failure | $\theta$, $\theta^2$ | `stats.expon(scale=theta)` | `=EXPON.DIST(x,1/theta,TRUE)` |
| t (df) | means with estimated SD | 0 ($\text{df} > 1$), $\frac{\text{df}}{\text{df}-2}$ ($\text{df} > 2$) | `stats.t(df)` | `=T.DIST(x,df,TRUE)` |
| Chi-square (df) | counts, variances | df, 2df | `stats.chi2(df)` | `=CHISQ.DIST(x,df,TRUE)` |
| Beta $(a, b)$ | Bayesian proportion | $\frac{a}{a+b}$, $\frac{ab}{(a+b)^2(a+b+1)}$ | `stats.beta(a, b)` | `=BETA.DIST(x,a,b,TRUE)` |

In SciPy, every distribution has `.pmf`/`.pdf`, `.cdf`, `.sf` ($= 1 - \text{cdf}$), `.ppf` (inverse CDF), `.mean()`, `.std()` and `.rvs()`.

### Estimate

| You want | Formula | Python |
| :--- | :--- | :--- |
| SE of a mean | $s/\sqrt n$ | `stats.sem(x)` |
| 95% CI for a mean | $\bar x \pm t^{*}_{n-1}\,s/\sqrt n$ | `stats.t.interval(0.95, n-1, loc=m, scale=se)` |
| CI for a proportion | Wilson interval | `proportion_confint(k, n, method="wilson")` |
| CI for a difference of proportions | Newcombe interval | `confint_proportions_2indep(k1, n1, k2, n2, method="newcomb")` |
| CI for a Poisson rate | $\chi^2$ exact | see `poisson_rate_ci` in `code/scenario.py` |
| CI for anything | bootstrap | `stats.bootstrap((x,), np.median)` |
| Sample size for a mean | $n \approx (z\,s/E)^2$ for margin $E$ | `TTestIndPower().solve_power(...)` |
| Sample size, A/B test | power analysis | `NormalIndPower().solve_power(proportion_effectsize(p2, p1), ...)` |

### Test

| Question | Test | Python | Spreadsheet |
| :--- | :--- | :--- | :--- |
| One mean vs. a value | one-sample t | `stats.ttest_1samp(x, mu0)` | `=T.DIST.2T(ABS(t), n-1)` |
| Two independent means | Welch t | `stats.ttest_ind(a, b, equal_var=False)` | `=T.TEST(a, b, 2, 3)` |
| Paired means | paired t | `stats.ttest_rel(before, after)` | `=T.TEST(a, b, 2, 1)` |
| Two proportions | z-test | `proportions_ztest([k1, k2], [n1, n2])` | build from `NORM.S.DIST` |
| Table of counts | chi-square | `stats.chi2_contingency(table)` | `=CHISQ.TEST(obs, exp)` |
| Small table | Fisher exact | `stats.fisher_exact(table)` | none built in |
| 3+ means | ANOVA + Tukey | `stats.f_oneway`, `stats.tukey_hsd` | Analysis ToolPak |
| Skewed, 2 groups | Mann–Whitney | `stats.mannwhitneyu(a, b)` | none built in |
| Skewed, paired | Wilcoxon signed-rank | `stats.wilcoxon(before, after)` | none built in |
| Skewed, 3+ groups | Kruskal–Wallis | `stats.kruskal(a, b, c)` | none built in |
| Any difference | permutation test | `stats.permutation_test(...)` | none built in |
| Two Poisson rates | score test | `statsmodels.stats.rates.test_poisson_2indep` | none built in |
| Many tests | multiplicity correction | `statsmodels.stats.multitest.multipletests` | divide $\alpha$ by $m$ |

### Model

| You want | Python (statsmodels formula) | Spreadsheet |
| :--- | :--- | :--- |
| Straight line | `smf.ols("y ~ x", data=df).fit()` or `stats.linregress(x, y)` | `=SLOPE`, `=INTERCEPT`, `=RSQ`, `=LINEST` |
| Several predictors | `smf.ols("y ~ x1 + x2 + C(group)", data=df).fit()` | `=LINEST` with several columns |
| Curve | `smf.ols("y ~ x + I(x**2)", data=df).fit()` | add an $x^2$ column |
| Yes/no outcome | `smf.logit("y ~ x", data=df).fit()` | none built in |
| Counts with exposure | `smf.glm("y ~ x", data=df, family=sm.families.Poisson(), offset=np.log(df.exposure)).fit()` | none built in |
| Read it | `.summary()`, `np.exp(.params)` for odds or rate ratios, `.conf_int()` | |

### Bayes, Reliability, A/B

| You want | Rule |
| :--- | :--- |
| Beta-binomial update | prior Beta $(a, b)$ + $k$ of $n$ → Beta $(a+k, b+n-k)$ |
| MTBF | total operating time / failures |
| Survive time $t$ (constant rate) | $e^{-t/\text{MTBF}}$; to MTBF itself: 37% |
| Control limits (X-bar) | center ± 3 × (SD / $\sqrt{\text{subgroup size}}$) |
| Independent uncertainties | add in quadrature: $\sqrt{u_1^2 + u_2^2}$ |
| False-positive chance across $m$ tests | $1 - 0.95^m$ |
| A/B checklist | one primary metric, power-based sample size, fixed duration, SRM check, look once |

### The Analysis Checklist

| Step | Done? |
| :--- | :--- |
| Question written as "rate/mean of X per Y, compared to Z" | |
| Data dictionary: types, units, denominators | |
| Raw rows checked: duplicates, min/max, units, types | |
| Plotted: histogram, box plot or scatter | |
| Treatment crosstabbed against likely confounders | |
| Estimate with a confidence interval | |
| Test chosen to fit the design (paired? counts? skewed?) | |
| Assumptions checked (residuals, dispersion) | |
| Effect size in human units | |
| Write-up: answer, method, caveats, what it can't tell you | |

## Appendix B: The "Pro Enough" Glossary

### A

- **A/A test:** An A/B test where both arms get the same version, used to check that the experiment system doesn't produce false wins.
- **A/B test (online controlled experiment):** A randomized experiment that splits users between a control (A) and a variant (B) and compares an outcome.
- **Absolute risk:** The actual probability of an outcome in a group, such as 2 in 1,000; compare with relative risk.
- **Adjusted $R^2$:** $R^2$ penalized for the number of predictors, so adding useless variables doesn't make a model look better.
- **Alpha ($\alpha$, significance level):** The false-positive rate you accept for a test, chosen in advance; commonly 0.05.
- **Alternative hypothesis ($H_1$):** The claim a test looks for evidence of, such as "the means differ."
- **Analysis ToolPak:** An Excel add-in with ANOVA, regression and other statistical tools.
- **ANOVA (Analysis of Variance):** A test of whether three or more group means are all equal, based on the ratio of between-group to within-group variation.
- **ASA (American Statistical Association):** The professional society whose 2016 statement set out six principles for using p-values.
- **Association:** Two variables tending to move together, whether or not one causes the other.

### B

- **Base rate:** How common something is before you look at any evidence, such as the prevalence of a disease; ignoring it is base-rate neglect.
- **Bathtub curve:** The typical failure-rate pattern over a product's life: early failures, a flat useful life, then wear-out.
- **Bayes' theorem:** The rule for updating a probability with evidence, $P(H \mid E) = P(E \mid H)P(H)/P(E)$.
- **Bayesian statistics:** An approach that treats unknown parameters as having probability distributions, updated from prior to posterior by data.
- **Benjamini–Hochberg procedure:** A multiple-comparison correction that controls the false discovery rate.
- **Bernoulli distribution:** One yes/no trial with success probability $p$.
- **Bessel's correction:** Dividing by $n - 1$ instead of $n$ when computing a sample variance, so it isn't biased low.
- **Beta distribution:** A distribution on 0 to 1, used as a prior and posterior for proportions.
- **Bias (statistical):** Systematic error that doesn't shrink with more data; also, an estimator's average error.
- **Binomial distribution:** The number of successes in $n$ independent trials with the same probability $p$.
- **Blinding:** Keeping participants or measurers unaware of who got which treatment.
- **Bonferroni correction:** Dividing $\alpha$ by the number of tests to control the chance of any false positive.
- **Bootstrap:** Estimating uncertainty by resampling the data with replacement many times and recomputing a statistic.
- **Box plot (box-and-whisker plot):** A chart of the median, quartiles and outliers of a dataset.
- **Bradford Hill considerations:** A 1965 checklist (strength, consistency, timing, dose–response, plausibility and more) for judging whether an observational association is likely causal.
- **Burn-in:** Running new units for a while before shipping to weed out early-life failures.

### C

- **Categorical (nominal) variable:** A variable whose values are labels with no order.
- **Causation:** One variable actually producing a change in another.
- **CDF (Cumulative Distribution Function):** $P(X \le x)$; the probability a random variable is at most $x$.
- **Central limit theorem (CLT):** The result that averages of many independent values are approximately normal, whatever the shape of the individual values.
- **Chi-square ($\chi^2$) distribution:** The distribution of a sum of squared standard normal values; used for tests on counts and variances.
- **Chi-square test:** A test comparing observed counts to expected counts, for independence in a table or for goodness of fit.
- **ClinicalTrials.gov:** The US public registry of clinical studies and their pre-specified outcomes.
- **Cluster sampling:** Randomly choosing whole groups and measuring everyone in them.
- **Coefficient:** A number multiplying a predictor in a regression model; the estimated effect of that predictor.
- **Coefficient of variation (CV):** SD divided by the mean; spread relative to size.
- **Cohen's $d$:** A standardized effect size: a difference in means divided by the SD.
- **Common-cause variation:** The ordinary noise of a stable process (Shewhart).
- **Complement:** The event that something does not happen; $P(\text{not } A) = 1 - P(A)$.
- **Conditional probability:** The probability of one event given that another has happened, $P(A \mid B)$.
- **Confidence interval (CI):** A range built by a method that captures the true parameter a stated fraction of the time (such as 95%) over repeated samples.
- **Confounder:** A variable that affects both the treatment and the outcome, creating a misleading association.
- **Confusion of the inverse:** Mistaking $P(A \mid B)$ for $P(B \mid A)$.
- **Conjugate prior:** A prior that produces a posterior in the same family, like the beta prior for binomial data.
- **Consistent estimator:** One that converges to the true value as the sample grows.
- **Contingency table:** A table of counts cross-classified by two categorical variables.
- **Continuous variable:** A numeric variable that can take any value in a range.
- **Control chart:** A time-ordered plot of a process statistic with control limits, used to detect special-cause variation.
- **Control group:** The comparison group that doesn't receive the treatment.
- **Control limits:** Lines on a control chart, usually at ±3 standard errors, that mark what a stable process does.
- **Convenience sample:** A sample of whoever is easiest to reach; often biased.
- **Correlation:** A measure of how closely two variables follow a straight-line (Pearson) or monotonic (Spearman) relationship.
- **Credible interval:** A Bayesian interval that contains the parameter with a stated posterior probability.
- **Cross Validated:** The statistics Q&A site at stats.stackexchange.com.
- **CSV (Comma-Separated Values):** A plain-text table format, one row per line.

### D

- **Data dictionary:** A table describing each column of a dataset: name, type, units and meaning.
- **DataFrame:** pandas' table object: rows and named columns.
- **Degrees of freedom (df):** The number of independent pieces of information left after estimating parameters; sets the shape of t and chi-square distributions.
- **Desmos:** A free browser-based graphing calculator.
- **Device-day:** One device observed for one day; a unit of exposure for rates.
- **Discrete variable:** A numeric variable that takes countable values, like counts.
- **Distribution:** A description of which values a random variable can take and how likely each is.

### E

- **Effect size:** How big a difference or relationship is, in raw or standardized units.
- **ESR (Equivalent Series Resistance):** The small internal resistance of a capacitor, in milliohms.
- **Estimate:** A number computed from a sample to approximate a population parameter.
- **Event:** A set of outcomes in a probability experiment.
- **Excel:** Microsoft's spreadsheet program.
- **Expected value ($E[X]$):** The probability-weighted average of a random variable; its long-run mean.
- **Experiment:** A study in which the researcher assigns the treatment.
- **Exploratory data analysis (EDA):** Looking at and plotting data before formal modeling (associated with John Tukey).
- **Exponential distribution:** The waiting time between events that occur at a constant rate; memoryless.
- **Exposure:** The amount of opportunity for events, such as device-days or visitor sessions; the denominator of a rate.
- **Extrapolation:** Using a model to predict outside the range of data it was fit on.

### F

- **F statistic:** The ratio of between-group to within-group variance in ANOVA.
- **False discovery rate (FDR):** The expected share of "significant" findings that are false.
- **False negative:** Missing a real effect (type II error).
- **False positive:** Declaring an effect that isn't there (type I error).
- **File-drawer problem:** Publication bias; null results go unpublished.
- **Fisher's exact test:** An exact test for small 2×2 tables.

### G

- **Garden of forking paths:** The way data-dependent analysis choices inflate false positives even without deliberate p-hacking (Gelman and Loken).
- **GeoGebra:** A free graphing and geometry app.
- **GLM (Generalized Linear Model):** A family of regression models including logistic and Poisson regression.
- **Goodness-of-fit test:** A test of whether observed counts match a hypothesized distribution.
- **Google Sheets:** Google's browser-based spreadsheet.
- **Group sequential design:** An experiment design with pre-planned interim looks and adjusted thresholds.
- **Guardrail metric:** A metric in an A/B test that must not get worse, such as page speed.
- **GUM (Guide to the Expression of Uncertainty in Measurement):** The international guide to evaluating and combining measurement uncertainty.

### H

- **HARKing (Hypothesizing After the Results are Known):** Presenting a pattern found in data as if it had been predicted.
- **Histogram:** A bar chart of how many values fall into each bin.
- **Hypothesis test:** A procedure for judging whether data is compatible with a null hypothesis.

### I

- **Independence:** Two events or variables where knowing one tells you nothing about the other.
- **Infant mortality (reliability):** Early-life failures from manufacturing defects.
- **Interaction:** When the effect of one variable depends on the value of another.
- **Intercept:** The predicted value of $y$ when all predictors are zero.
- **Interquartile range (IQR):** $Q_3 - Q_1$; the spread of the middle half of the data.
- **Interval scale:** Numeric data where differences are meaningful but zero is arbitrary, such as °C.

### J

- **Jupyter:** A notebook environment that mixes code, output and notes.

### K

- **Kaggle:** A website with free datasets, notebooks and data-science competitions.

### L

- **Law of large numbers:** Sample averages approach the true mean as the sample grows.
- **Least squares:** Fitting a model by minimizing the sum of squared residuals.
- **Left skew (negative skew):** A long tail toward small values.
- **LibreOffice Calc:** A free, open-source spreadsheet.
- **Likelihood:** How probable the observed data is under each possible parameter value.
- **LINE assumptions:** Linearity, Independence, Normality and Equal variance of errors in linear regression.
- **Linear regression:** Modeling an outcome as a straight-line function of predictors plus error.
- **Logistic regression:** Regression for a yes/no outcome that models the log-odds.
- **Log-odds:** The logarithm of $p/(1-p)$.

### M

- **MAD (Median Absolute Deviation):** The median distance of values from the median; a robust spread measure.
- **Mann–Whitney U test (Wilcoxon rank-sum test):** A rank-based test of whether one group tends to have larger values than another.
- **matplotlib:** The standard Python plotting library.
- **MCMC (Markov Chain Monte Carlo):** Simulation methods for computing Bayesian posteriors.
- **Mean:** The arithmetic average.
- **Measurement bias:** Systematic error from the instrument or question.
- **Median:** The middle value of sorted data.
- **Mediator:** A variable on the causal path from treatment to outcome; adjusting for it can hide a real effect.
- **Memoryless:** A property of the exponential distribution: past survival doesn't change future survival chances.
- **Minimum detectable effect:** The smallest effect an experiment is designed to detect with the planned power.
- **Mode:** The most common value.
- **MTBF (Mean Time Between Failures):** Total operating time divided by the number of failures, for repairable systems.
- **MTTF (Mean Time To Failure):** The same idea for items that are replaced rather than repaired.
- **Multicollinearity:** Predictors so correlated that a regression can't separate their effects.
- **Multiple comparisons:** Running many tests, which inflates the chance of false positives.
- **Multiple regression:** Regression with more than one predictor.
- **Mutually exclusive:** Events that can't both happen.

### N

- **Naive Bayes:** A classifier that applies Bayes' theorem while treating features as independent.
- **Natural experiment:** A situation where something outside the researcher's control assigns a treatment in a nearly random way.
- **Natural frequencies:** Expressing probabilities as counts out of a concrete number, such as "95 of 10,000."
- **Negative binomial model:** A count model that allows variance greater than the mean.
- **Newcombe interval:** A confidence interval for a difference between two proportions, built from Wilson intervals.
- **NIST (National Institute of Standards and Technology):** The US measurement-science agency; publishes measurement-uncertainty and statistics handbooks.
- **Nonparametric test:** A test that doesn't assume a particular distribution, usually based on ranks.
- **Nonresponse bias:** Bias because people who don't respond differ from those who do.
- **Normal distribution (Gaussian):** The symmetric bell curve defined by a mean and SD.
- **Novelty effect:** A temporary change in behavior because something is new.
- **Null hypothesis ($H_0$):** The default claim a test checks, usually "no effect" or "no difference."
- **Number needed to treat (NNT):** How many people must be treated to prevent one bad outcome; 1 divided by the absolute risk reduction.
- **NumPy:** The core Python library for arrays and numerical computing.

### O

- **Observational study:** A study that records what happens without assigning treatments.
- **Odds:** $p/(1-p)$; the ratio of the chance something happens to the chance it doesn't.
- **Odds ratio:** The factor by which the odds change; the exponentiated logistic regression coefficient.
- **Offset:** A term with a fixed coefficient of 1 in a regression, used to model rates by including $\log(\text{exposure})$.
- **One-sided test:** A test that looks for an effect in only one direction.
- **Ordinal variable:** Categories with a natural order but uneven gaps.
- **OSF (Open Science Framework):** A free platform for sharing research materials and pre-registrations.
- **Outlier:** A value far from the rest of the data.
- **Overdispersion:** Count data with more variance than a Poisson model expects.
- **Overfitting:** A model fitting noise in the sample rather than the real pattern.

### P

- **p95, p99:** The 95th and 99th percentiles, common in latency reporting.
- **Paired data:** Two measurements on the same unit, such as before and after.
- **pandas:** The standard Python library for tables (DataFrames).
- **Parameter:** A number describing a population, usually unknown.
- **PDF (Probability Density Function):** For continuous variables, the curve whose area gives probabilities.
- **Pearson correlation ($r$):** The standard measure of linear association, from $-1$ to $+1$.
- **Peeking:** Checking an experiment's results repeatedly and stopping when they look significant; inflates false positives.
- **Percentile:** The value below which a given percentage of the data falls.
- **Permutation test:** A test that shuffles group labels to see how often chance produces a result as extreme as observed.
- **p-hacking:** Trying analyses until one produces $p < 0.05$.
- **PMF (Probability Mass Function):** For discrete variables, $P(X = k)$ for each value.
- **Point estimate:** A single best-guess number for a parameter.
- **Poisson distribution:** The number of events in an interval when events occur independently at a constant rate.
- **Poisson regression:** Regression for counts that models the log of the rate.
- **Population:** The whole group you want to draw conclusions about.
- **Positive predictive value (PPV):** The probability that a positive test result is a true positive.
- **Posterior:** In Bayesian statistics, the updated distribution of a parameter after seeing data.
- **Post-hoc test:** A follow-up test after ANOVA to find which groups differ, such as Tukey's HSD.
- **Power:** The probability a test detects an effect of a given size when it exists; $1 - \beta$.
- **Prediction interval:** A range likely to contain a single new observation; wider than a confidence interval for the mean.
- **Pre-registration:** Recording hypotheses and analysis plans before collecting data.
- **Prior:** In Bayesian statistics, the distribution of a parameter before seeing the data.
- **Probability:** A number from 0 to 1 measuring how likely an event is.
- **p-value:** The probability, if the null hypothesis were true, of data at least as extreme as observed.
- **PyMC:** A Python library for Bayesian modeling.
- **Python:** The general-purpose programming language used throughout this guide.

### Q

- **Quartiles ($Q_1$, $Q_3$):** The 25th and 75th percentiles.

### R

- **R:** A free programming language built for statistics.
- **$R^2$ (coefficient of determination):** The fraction of variation in the outcome explained by a model.
- **Random sample (simple):** A sample where every member of the population has the same chance of selection.
- **Random variable:** A number whose value comes from a random process.
- **Randomization:** Using chance to assign treatments, which balances confounders on average.
- **Randomized controlled trial (RCT):** An experiment with random assignment and a control group.
- **Rate ratio (RR):** One rate divided by another; the exponentiated Poisson regression coefficient.
- **Ratio scale:** Numeric data with a true zero, where ratios are meaningful.
- **Registered report:** A paper accepted on the strength of its plan before results are known.
- **Regression to the mean:** Extreme measurements tending to be followed by less extreme ones.
- **Relative risk:** A ratio of risks between two groups.
- **Replication crisis:** The discovery that many published findings fail to reproduce in repeat studies.
- **Residual:** Observed value minus a model's prediction.
- **Right skew (positive skew):** A long tail toward large values.
- **Robust statistic:** One that isn't thrown off much by outliers, such as the median.

### S

- **Sample:** The part of the population you actually measure.
- **Sample ratio mismatch (SRM):** An A/B test split that differs from the planned ratio by more than chance; a sign of a bug.
- **Sample space:** The set of all possible outcomes.
- **Sampling error:** The difference between a sample statistic and the population value due to chance.
- **SciPy:** A Python library of scientific tools; `scipy.stats` holds distributions and tests.
- **Score test:** A test computed under the null hypothesis; statsmodels uses one to compare two Poisson rates.
- **Seed (random):** A starting value that makes simulated random numbers reproducible.
- **Selection bias:** Bias from how units were chosen.
- **Sensitivity:** The fraction of true positives a test catches.
- **Sequential test (always-valid test):** A test designed to allow repeated looks without inflating false positives.
- **Simpson's paradox:** A trend in every subgroup that reverses or vanishes when groups are combined.
- **Skewness:** A measure of asymmetry in a distribution.
- **SKU (Stock Keeping Unit):** A product code; an identifier, not a number to average.
- **Spearman correlation ($\rho$):** Correlation of ranks; measures monotonic association.
- **Special-cause variation:** Variation from a specific change in a process (Shewhart).
- **Specificity:** The fraction of true negatives a test correctly clears.
- **Stan:** A language and engine for Bayesian modeling.
- **Standard deviation (SD):** The square root of the variance; a typical distance from the mean.
- **Standard error (SE):** The standard deviation of an estimate across repeated samples.
- **Standard normal:** The normal distribution with mean 0 and SD 1.
- **Statistic:** A number computed from a sample.
- **Statistical significance:** A result with a p-value below the chosen $\alpha$; not the same as importance.
- **statsmodels:** A Python library for statistical models, tests and power analysis.
- **Stratification:** Analyzing within subgroups (strata) to remove the effect of a confounder; or sampling within subgroups.
- **Stratified sampling:** Splitting a population into groups and sampling randomly within each.
- **Survivorship bias:** Bias from looking only at units that made it through some filter.
- **Systematic error:** Measurement error with a consistent direction; bias.
- **Systematic sampling:** Choosing every $k$-th item.

### T

- **t-distribution:** A bell-shaped distribution with fatter tails than the normal, used when the SD is estimated from a small sample.
- **Telemetry:** Data devices send back automatically about their own operation.
- **Tidy data:** One row per observation, one column per variable.
- **Tolerance stack-up:** How part tolerances combine in an assembly; statistically, variances add.
- **Treatment:** The intervention or condition whose effect is being studied.
- **Trimmed mean:** A mean computed after dropping a fraction of the highest and lowest values.
- **t-test:** A test comparing a mean to a value (one-sample), two means (two-sample, Welch), or paired differences.
- **Tukey's fences:** Outlier limits at $Q_1 - 1.5\,\text{IQR}$ and $Q_3 + 1.5\,\text{IQR}$.
- **Tukey's HSD (Honestly Significant Difference):** A post-hoc test comparing all pairs of groups after ANOVA.
- **Two-sided test:** A test that looks for an effect in either direction.
- **Type I error:** Rejecting a true null hypothesis (false positive).
- **Type II error:** Failing to reject a false null hypothesis (false negative).

### U

- **Unbiased estimator:** An estimator that is right on average over repeated samples.
- **Underpowered study:** A study too small to reliably detect the effects it's looking for.
- **Uniform distribution:** All values in a range equally likely.
- **uv:** A fast Python package and project manager that can run scripts with dependencies in throwaway environments.

### V

- **Variance:** The average squared distance from the mean.
- **Voluntary response bias:** Bias from samples where people choose to participate.

### W

- **Wald interval:** The simple estimate ± 1.96 SE interval; unreliable for proportions with small samples or extreme values.
- **Weibull distribution:** A flexible lifetime distribution that can model early, random and wear-out failures.
- **Weighted mean:** An average where each value counts in proportion to a weight, such as group size.
- **Welch's t-test:** A two-sample t-test that doesn't assume equal variances.
- **Western Electric rules:** A set of control-chart run rules for detecting patterns within control limits.
- **Wilcoxon signed-rank test:** A rank-based test for paired data.
- **Wilson interval:** A confidence interval for a proportion that behaves well for small samples and extreme proportions.
- **Winner's curse:** The tendency of results that pass a significance threshold to overestimate the true effect.
- **Wolfram Alpha:** An online computational engine, handy for checking formulas.

### X

- **X-bar chart:** A control chart of subgroup means.

### Z

- **z-score:** How many standard deviations a value lies from the mean.
- **z-test:** A test using the normal distribution, such as the two-proportion z-test.

## Appendix C: Where to Learn More

### Books

- ***OpenIntro Statistics*** (Diez, Çetinkaya-Rundel, Barr): a solid, friendly intro textbook under an open license; check openintro.org for current free and paid formats.
- ***Think Stats*, 3rd edition** (Allen Downey, O'Reilly, 2025): statistics through Python code, with the full text free online. The closest match to this guide's approach.
- ***Think Bayes*, 2nd edition** (Allen Downey, O'Reilly): Bayesian statistics with Python and simulation instead of heavy math.
- ***Practical Statistics for Data Scientists*** (Bruce, Bruce and Gedeck, O'Reilly): the concepts working data people use, with R and Python examples.
- ***The Art of Statistics*** (David Spiegelhalter): a beautifully written tour of statistical thinking for general readers.
- ***How to Lie with Statistics*** (Darrell Huff, 1954): short, funny and still the best introduction to misleading numbers and charts.
- ***Naked Statistics*** (Charles Wheelan): a light, readable intuition builder.
- ***Statistics*** (Freedman, Pisani and Purves, Norton): a classic, deeply conceptual intro that cares about what the numbers mean.
- ***Statistical Rethinking*** (Richard McElreath, CRC Press): the best next step for Bayesian modeling; the author's recorded lectures are free on YouTube.
- ***An Introduction to Statistical Learning, with Applications in Python*** (James, Witten, Hastie, Tibshirani, Taylor; Springer, 2023): the bridge from regression to machine learning; the authors offer the PDF free at statlearning.com.
- ***Trustworthy Online Controlled Experiments*** (Kohavi, Tang and Xu, Cambridge University Press, 2020): the practitioner's book on A/B testing from people who ran experimentation at Microsoft, Google and LinkedIn.
- ***Bayesian Methods for Hackers*** (Cameron Davidson-Pilon): probabilistic programming with Python, free online as notebooks.

### Official Docs and Reference Sites

- **SciPy `scipy.stats` documentation:** every distribution and test, with examples.
- **statsmodels documentation:** regression, GLMs, power and proportion tools.
- **pandas user guide:** loading, cleaning, grouping and reshaping tables.
- **NIST/SEMATECH e-Handbook of Statistical Methods:** a free, engineering-oriented reference covering measurement, reliability, control charts and experiment design.
- **The ASA statement on p-values** (Wasserstein and Lazar, *The American Statistician*, 2016): short and worth reading in full.
- **Seeing Theory** (Brown University): free interactive visualizations of probability and statistics concepts.

### YouTube

- **StatQuest with Josh Starmer:** clear, cheerful explanations of tests, regression and machine-learning statistics.
- **3Blue1Brown:** gorgeous visual explanations, including Bayes' theorem and the central limit theorem.
- **Khan Academy statistics and probability:** step-by-step practice from the basics.

### Communities and Practice

- **Cross Validated** (stats.stackexchange.com): the Q&A site for statistics questions; search before asking.
- **Kaggle:** free datasets and notebooks to practice exploration and modeling.
- **R and *R for Data Science*:** R is the other big language for statistics, and *R for Data Science* (Wickham, Çetinkaya-Rundel, Grolemund, 2nd edition, free online) is a great way in if your field uses it.
- **Your own data:** your fitness tracker, your commute times, your build logs. Write a question, collect, explore, estimate. The best practice dataset is one you care about.

### In This Series

- *The "Pro Enough" Guide to Python* for the language itself.
- *The "Pro Enough" Guide to Spreadsheets* for the spreadsheet side of analysis.
- *The "Pro Enough" Guide to Discrete Math* for counting and combinatorics.
- *The "Pro Enough" Guide to Calculus* for densities and integrals.
- *The "Pro Enough" Guide to Linear Algebra* for the matrix math behind regression and PCA.
- *The "Pro Enough" Guide to Logical Fallacies & Debate Strategies* for misleading arguments with numbers.
- *The "Pro Enough" Guide to Personal Finance & Wealth Building* for risk and expected value with your own money.
- *The "Pro Enough" Guide to Building LLMs* for probability inside machine learning models.
- *The "Pro Enough" Guide to Building Lasers, Sonar & Sensing Devices* for measurement noise in real sensors.

## Appendix D: Answers to the Try It Yourself Problems

Every number below was produced by `code/answers.py` (run it after `make_data.py` and `scenario.py`).

**§1.** Open-ended. The usual gap is (c): a number with no comparison ("crashes are down to 29") can't tell you whether anything changed.

**§2.** With seed 42 you get 95 sixes and a mean of 3.463; with seed 7, 109 sixes and a mean of 3.583. Rerunning with the same seed reproduces every number exactly; only changing the seed changes them.

**§3.** (a) continuous; (b) discrete; (c) ordinal; (d) nominal (categorical); (e) continuous; (f) nominal: an ID stored as text, even if it looks numeric.

**§4.** (a) Selection/voluntary response: people who use a fitness app already exercise more. (b) Nonresponse: people most annoyed by the emails have often unsubscribed or ignore them. (c) Nonresponse/selection: founders willing to talk about failure differ from those who won't. (d) Survivorship: devices that died stopped reporting.

**§5.** (a) Observational; confounder: beta users are more technical and use the app differently. (b) Experiment. (c) Observational; confounders: job type, fitness, income, health awareness. (d) Experiment.

**§6.** Mean 48.86 mA, median 41 mA. Report the median (or the mean of the six typical boards) and flag the 95 mA board separately for investigation.

**§7.** Sample SD 20.38 mA, population SD 18.86 mA, $Q_1 = 40.5$, $Q_3 = 42.5$, IQR = 2.0 mA. The IQR describes the six normal boards; both SDs are dominated by the 95.

**§8.** Fences 37.5 and 45.5 mA, so 95 is flagged. Questions: was the measurement right (range, probe, units)? Is that board different (a short, a stuck peripheral, a different revision)?

**§9.** Resistor $z = 2.30$; cell $z = 2.67$. The 4.60 V cell is more unusual.

**§10.** Open-ended.

**§11.** (a) $6/36 = 1/6$; a 100,000-roll simulation gives about 0.165. (b) All up: $0.99^3 = 0.970$; at least one up: $1 - 0.01^3 = 0.999999$. (c) Shared power, network, data center, software release or configuration.

**§12.** (a) $588/970 = 294/485 \approx 0.606$. (b) $\frac{4}{52}\cdot\frac{3}{51} = \frac{1}{221} \approx 0.00452$.

**§13.** Of 100,000 chips, 100 are defective and 99 of them are flagged; 99,900 are good and 999 of them are flagged. $P(\text{defective} \mid \text{flagged}) = 99/1098 \approx 0.090$, about 9%.

**§14.** (a) $P(0) = 1/8$, $P(1) = 3/8$, $P(2) = 3/8$, $P(3) = 1/8$. (b) $E[X] = 1.5$, $\mathrm{Var}(X) = 0.75$. (c) Simulation gives about 1.503 and 0.750.

**§15.** (a) $P(0) = 0.3642$; $P(\ge 3) = 0.0784$. (b) $P(\ge 5) = 0.0527$; $P(0) = 0.1353$.

**§16.** (a) 0.0455 (the spec is exactly ±2 SD). (b) $1 - e^{-0.2} = 0.1813$.

**§17.** The CLT predicts SD $2/\sqrt{100} = 0.2$; simulation gives 0.200. Averages of 2 are still clearly right-skewed (skewness about 1.43): not normal yet.

**§18.** (a) SE = $4/\sqrt{25} = 0.8$ g; quadruple the sample, to 100, to halve it. (b) SE ≈ 0.0129: the estimated 9.2% error rate would typically be off by about 1.3 percentage points from sample to sample.

**§19.** Mean 3.305 V, SD 0.0160 V, SE 0.0057 V, 95% CI 3.292 to 3.318 V. The statement is wrong: the CI is for the *mean* voltage; individual readings spread much more widely.

**§20.** Two-sided $p = 0.0569$: don't reject at 0.05. That doesn't prove fairness; it means 100 flips can't rule out a modest bias. One-sided $p = 0.0284$, legitimate only if "more heads" was the pre-stated question before flipping.

**§21.** (a) About 176 per group (175.4, rounded up). (b) Halving $d$ roughly quadruples $n$: about 700 (699 by calculation).

**§22.** (a) $z = 1.753$, $p = 0.0796$: not significant at 0.05. (b) $\chi^2 = 3.074 = z^2$, same p-value. (c) "Crashes fell from 3.0% to 1.8%, but with 1,000 sessions each we can't yet tell that from chance; collect more sessions before claiming it."

**§23.** Welch $p = 0.0074$, Mann–Whitney $p = 0.0127$: they agree. With no outliers and similar spreads, report Welch's t-test with the CI for the difference in means.

**§24.** The mean's percentile bootstrap CI is about 104 to 323.5 ms (with that seed), vs. 100 to 117.5 ms for the median. The mean depends heavily on whether the 960 ms value is drawn, and how many times, so resamples swing widely and the interval stretches toward high values.

**§25.** (a) $r = 0.775$. (b) Causal: reviewers catch bugs. Reverse: teams with calmer, lower-bug codebases have time to spare for more reviewers. Confounder: team experience or codebase maturity affects both.

**§26.** X: simple 90%, complex 30%, overall 120/300 = 40%. Y: simple 85%, complex 25%, overall 195/300 = 65%. X is better at both kinds; it looks worse overall because most of its tickets are complex. Compare within ticket type.

**§27.** Slope 1.99, intercept 0.05, $R^2 = 0.9973$, prediction at $x = 6$: 11.99. Not at $x = 50$: far outside the data.

**§28.** (a) $9.086 + 0.059(20) - 0.486(3) = 8.808$ h. (b) $e^{5 \times 0.1589} \approx 2.21$.

**§29.** (a) Beta(10, 2): mean 0.833, $P(p > 0.85) = 0.508$. (b) Beta(91, 11): mean 0.892, 95% CrI 0.825 to 0.944, $P(p > 0.85) = 0.907$. More data narrows the posterior and makes you much surer the rate exceeds 85%.

**§30.** (a) MTBF = 3,000 h; $P(\text{survive 500 h}) = e^{-1/6} \approx 0.846$. (b) Mean 2.500 V, SD 0.0026 V, SE 0.0013 V; the mean equals the reference, so no evidence of bias.

**§31.** (a) About 14,745 per arm. (b) $1 - 0.95^{10} = 0.401$; Bonferroni threshold 0.005.

**§32.** Open-ended. Typical (a): firmware 3.2's rate ratio with a CI; (b) non-random rollout and varying observation time; (c) a rate ratio near 1 with a narrow CI.

**§33.** Per 1,000 device-days: north 2.34, central 3.09, south 3.54. The south is warmest, and each degree raises the lockup rate, so the ranking fits.

**§34.** Rev C: 1.88 per 1,000 device-days, 95% CI 1.56 to 2.25.

**§35.** Within-region rate ratios: north 0.801, central 0.553, south 0.491. They don't converge on 0.75; they scatter around the naive value, because region is balanced across firmware and wasn't the confounder. Hardware revision was.

**§36.** Without temperature: rate ratio 0.744 (95% CI 0.602 to 0.920), almost the same as 0.752. Temperature affects lockups but is balanced between firmware groups, so omitting it barely changes the firmware estimate; hardware revision was unbalanced, so omitting it biased the estimate badly.

**§37.** Days 1–8: control 3.66%, variant 4.47%, $p = 0.034$, 95% CI for the difference 0.06 to 1.58 points (width 1.52). Days 1–28: CI 0.40 to 1.23 points (width 0.84). At day 8 the effect could have been negligible or huge, and stopping at the first significant look inflates false positives (Section 31).

**§38.** Open-ended. At 1,300 visitors a day, the measured 0.81-point lift is about 318 extra sign-ups a month (roughly 160 to 480 using the CI).

**§39.** Open-ended. Questions: observational or experimental? How was "overweight" measured? Absolute rates? Who funded it? Confounders: overall diet quality, sleep and work schedules, income, exercise habits.

**§40.** Problems: (1) averaging two rates from very different sample sizes; the overall rate is $13/550 \approx 2.4\%$, not 4%. (2) B has only 3 errors in 50 requests, so its rate is very uncertain. (3) The difference isn't significant: Fisher's exact $p = 0.11$ (the z-test gives 0.076, and is shaky with 3 events). (4) Even if real, a higher error rate doesn't show migration is the right fix.
