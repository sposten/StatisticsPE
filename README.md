# StatisticsPE — The "Pro Enough" Guide to Statistics & Probability

A friendly, practical, zero-gatekeeping introduction to statistics and probability for students and young engineers: describe data honestly, reason about chance, test and estimate without fooling yourself, and write conclusions that say what the data can't tell you.

## Files in This Repository

- **[`pro-enough-statistics-guide.md`](pro-enough-statistics-guide.md)** — Full Markdown source (with TeX math, Mermaid diagrams, tables, and exercises).
- **[`pro-enough-statistics-guide.html`](pro-enough-statistics-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-statistics-guide.pdf`](pro-enough-statistics-guide.pdf)** — Ready-to-share PDF version.
- **[`code/`](code/)** — Python scripts that produce every number in the guide: worked examples by part, the running scenario (`make_data.py` simulates the data with fixed seeds, `scenario.py` analyzes it), and `answers.py` for Appendix D.
- **[`figures/`](figures/)** — SVG figures and `make_figures.py`, which regenerates them.

## What's Inside

1. **Part 1: Foundations** — Why statistics (and a 90-second history from Pascal and Fermat to the bootstrap), a Python + spreadsheet lab, data types, populations and samples, sampling bias, and experiments vs. observational studies.
2. **Part 2: Describing Data** — Mean, median and mode; SD, IQR and why $n-1$ (STDEV.S vs. STDEV.P); histograms, box plots, skew and outliers; percentiles and z-scores; honest charts and how charts lie.
3. **Part 3: Probability** — The rules, conditional probability and independence, Bayes' theorem with base rates (medical tests, spam filters), random variables, expectation and variance, the distributions that matter, and the law of large numbers and central limit theorem by simulation.
4. **Part 4: Inference** — Standard errors, what a 95% confidence interval actually means, hypothesis tests and the ASA statement on p-values, power and effect size, t-tests, proportions, chi-square, ANOVA, nonparametric tests, bootstrapping and permutation tests.
5. **Part 5: Relationships and Models** — Correlation vs. causation, Simpson's paradox, linear, multiple and logistic regression, Bayesian beta-binomial updating, reliability (MTBF, bathtub curve), measurement error and control charts, and A/B testing for engineers (sample size, peeking, multiple comparisons).
6. **Part 6: "Did the Firmware Fix It?"** — A running project: clean fleet telemetry, estimate lockup rates, test, discover a confounder, fit a Poisson regression, run a sign-up page A/B test, and write an honest one-page conclusion. Ends with reading a study critically and the "My numbers don't make sense, now what?" playbook.
7. **Appendix A:** The "Pro Enough" Statistics Cheat Sheet (Python and spreadsheet side by side).
8. **Appendix B:** A–Z Glossary.
9. **Appendix C:** Where to Learn More.
10. **Appendix D:** Answers to every Try It Yourself exercise.

## Build

Run the code (from `code/`) and regenerate the figures (from the repo root):

```bash
cd code
uv run --no-project --with numpy --with scipy --with pandas --with statsmodels python make_data.py
uv run --no-project --with numpy --with scipy --with pandas --with statsmodels python scenario.py
uv run --no-project --with numpy --with scipy --with pandas --with statsmodels python answers.py
cd ..
uv run --no-project --with numpy --with scipy --with pandas --with statsmodels --with matplotlib python figures/make_figures.py
```

Build the HTML and PDF with the Pro Enough kit:

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-statistics-guide.md
```

## Read It Online

The latest edition of every guide in the series is at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-statistics-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
