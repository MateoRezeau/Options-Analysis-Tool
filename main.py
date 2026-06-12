import engine
import matplotlib.pyplot as plt

print("--- Monte Carlo Option pricing ---")
S0 = float(input("Stock price (S0): "))
K = float(input("Strike price (K): "))
T = float(input("Time to maturity in years (T): "))
r = float(input("Risk-free rate (r): "))
sigma = float(input("Volatility coefficient (σ): "))
n = int(input("Number of simulations (n): "))
option_type = input("Option type (call/put): ").lower()

price, ST = engine.monte_carlo_option_price(S0, K, T, r, sigma, n, option_type)
theoretical_price = engine.bsm_price(S0, K, T, r, sigma, option_type)
delta, gamma, vega, rho = engine.calculate_greeks(S0, K, T, r, sigma, option_type)

# Output
if price is not None:
    print(f"\n{option_type.capitalize()} price: {price:.4f}")
    print(f"BSM Theoretical price: {theoretical_price:.4f}")
    print(f"Absolute Difference:   {abs(price - theoretical_price):.4f}")
    print(f"Delta: {delta:.4f}")
    print(f"Gamma: {gamma:.4f}")
    print(f"Vega:  {vega:.4f}")
    print(f"Rho:   {rho:.4f}")
    
    plt.figure(figsize=(10, 6))
    plt.hist(ST, bins=100, color='royalblue', alpha=0.7, edgecolor='white')
    plt.axvline(K, color='red', linestyle='dashed', linewidth=2, label=f'Strike Price ({K})')
    plt.show()
else:
    print("\nError: Invalid option type selected.")
