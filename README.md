# Options Analysis Tool

A Python-based option pricing tool that combines **Monte Carlo simulation** with the **Black-Scholes-Merton (BSM)** analytical model, including full Greeks computation and payoff distribution visualization.

---

## Features

- **Monte Carlo simulation** — prices European call and put options via stochastic path generation
- **BSM analytical pricing** — provides a theoretical benchmark for direct comparison
- **Greeks calculation** — computes Delta, Gamma, Vega, and Rho via finite-difference approximations
- **Distribution chart** — plots the simulated terminal stock price (S_T) histogram against the strike price

---

## Requirements

- Python 3.8+
- `numpy`
- `scipy`
- `matplotlib`

Install dependencies with:

```bash
pip install requirements.txt
```

---

## Usage

Run the program from the terminal:

```bash
python main.py
```

You will be prompted to enter the following parameters:

| Parameter | Description | Example |
|-----------|-------------|---------|
| `S0` | Current stock price | `100` |
| `K` | Strike price | `105` |
| `T` | Time to maturity (in years) | `1.0` |
| `r` | Risk-free interest rate (decimal) | `0.05` |
| `σ` | Volatility (decimal) | `0.20` |
| `n` | Number of Monte Carlo simulations | `100000` |
| `option_type` | Option type: `call` or `put` | `call` |

### Sample Output

```
--- Monte Carlo Option pricing ---
Stock price (S0): 100
Strike price (K): 105
Time to maturity in years (T): 1.0
Risk-free rate (r): 0.05
Volatility coefficient (σ): 0.20
Number of simulations (n): 100000
Option type (call/put): call

Call price:           7.9823
BSM Theoretical price: 8.0214
Absolute Difference:   0.0391
Delta: 0.5371
Gamma: 0.0187
Vega:  0.3752
Rho:   0.4613
```

A histogram of the simulated terminal stock prices is displayed, with the strike price marked as a dashed vertical line.

---

## Methodology

### Monte Carlo Simulation

Terminal stock prices are simulated under the risk-neutral measure using Geometric Brownian Motion (GBM):

$$S_T = S_0 \cdot \exp\left[\left(r - \frac{\sigma^2}{2}\right)T + \sigma\sqrt{T} \cdot Z\right], \quad Z \sim \mathcal{N}(0,1)$$

The option price is the discounted average payoff across all simulations:

$$C \approx e^{-rT} \cdot \frac{1}{n} \sum_{i=1}^{n} \max(S_T^{(i)} - K,\ 0)$$

### Black-Scholes-Merton (Analytical)

Used as the theoretical benchmark. The BSM closed-form solution provides the exact fair value under constant volatility and interest rate assumptions.

### Greeks (Finite Differences)

| Greek | Method |
|-------|--------|
| Delta | Central difference on S |
| Gamma | Second-order central difference on S |
| Vega  | Forward difference on σ (per 1% move) |
| Rho   | Forward difference on r (per 1% move) |

---

## Limitations

- Supports **European options only** (no early exercise)
- Assumes **constant volatility** and **risk-free rate**
- No dividend adjustment
- Simulation accuracy improves with larger `n` (recommended: ≥ 100,000)

