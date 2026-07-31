# Monte Carlo Stock Price Simulation

A from-scratch Monte Carlo simulation in pure Python that models the range of possible future stock price outcomes, and explores how volatility affects risk — independent of average expected return.

## What this project does

1. Simulates thousands of possible future price paths for a stock using a random walk model
2. Analyzes the distribution of final outcomes (not just a single prediction)
3. Converts that distribution into concrete probability estimates and confidence ranges
4. Tests how volatility (independent of drift/trend) affects the likelihood of loss and the width of realistic outcomes

## Why Monte Carlo simulation

A single predicted price is a guess dressed up as certainty. Monte Carlo simulation instead runs many random possible futures and looks at the full spread of outcomes, giving an honest picture of uncertainty. This is the same core technique used in real quant finance for options pricing, Value at Risk (VaR) estimation, and portfolio risk analysis.

## Methodology

- **Price generation**: each day's price changes by a random percentage within a volatility range, plus an optional constant drift (trend)
- **Simulation size**: 5,000 independent price paths per configuration, chosen after confirming (in a related backtesting project) that smaller sample sizes produce unstable, misleading estimates
- **Distribution analysis**: final-day outcomes across all simulated paths were plotted as a histogram and summarized using percentiles (a 90% confidence range) rather than a single average
- **Controlled comparison**: volatility was varied while holding drift constant, isolating its effect from the underlying trend

## Key findings

**1. Final outcomes form a bell-shaped (approximately normal) distribution.**
This matches the Central Limit Theorem's prediction: compounding many small independent random changes tends to produce a normal-ish distribution in the result, and is the same underlying assumption behind the Geometric Brownian Motion model used broadly in quantitative finance.

**2. A single average outcome hides a very wide realistic range.**
With 0.05%/day drift and 2% volatility over 100 days: 32.6% of simulations ended above a 10% gain, but 34.1% ended in a loss — despite a positive average trend. The 90% confidence range spanned roughly 86 to 126, a 40-point swing on a starting price of 100.

**3. Volatility alone — with drift held constant — dramatically changes the odds of loss.**

| Volatility | Loss Probability | 90% Range |
|---|---|---|
| 1% | 20.7% | [95.63, 115.56] |
| 2% | 36.1% | [86.38, 126.29] |
| 4% | 46.1% | [70.01, 148.95] |

Loss probability more than doubled from low to high volatility, even though the expected (average) trend never changed.

**4. This demonstrates volatility drag: percentage losses and gains are asymmetric.**
A 20% drop followed by a 20% gain doesn't break even (100 → 80 → 96) — the loss reduces the base you're compounding from. Higher volatility means more of these asymmetric swings, which drags down the *typical* outcome even when the *average* outcome (drift) is unchanged. This is a real, named effect in quantitative finance and a core reason diversification is valuable: it reduces portfolio volatility without necessarily reducing expected return.

## Visualizations

- A "fan chart" of all simulated price paths, showing how uncertainty compounds over time
- A histogram of final-day prices across all simulations, with the starting price and average outcome marked

## What I'd explore next

- Model volatility using a proper statistical distribution (e.g., normal/log-normal) rather than a uniform random range, for a more realistic simulation
- Apply this same framework to real historical volatility estimates, once real market data is incorporated
- Extend to a simple options-pricing exercise, since Monte Carlo simulation is a standard technique for that in practice

## Tech used

Pure Python (`random`, `matplotlib`) — no external data dependencies.

## Reflection

The most interesting result wasn't the probability numbers themselves, but discovering volatility drag empirically — that two scenarios with identical average trend can have very different real odds of ending in a loss. That's a genuinely non-obvious finance concept, and simulating it directly made it click in a way that just reading about it wouldn't have.
