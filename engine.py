import numpy as np
from scipy.stats import norm

def monte_carlo_option_price(S0, K, T, r, sigma, n, option_type):
    z = np.random.standard_normal(n)
    ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * z)

    if option_type == 'call':
        payoffs = np.maximum(ST - K, 0)
    elif option_type == 'put':
        payoffs = np.maximum(K - ST, 0)
    else:
        return None, None
      
    price = np.exp(-r * T) * np.mean(payoffs)
    return price, ST

def bsm_price(S0, K, T, r, sigma, option_type):
    d1 = (np.log(S0 / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    if option_type == 'call':
        price = S0 * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    elif option_type == 'put':
        price = K * np.exp(-r * T) * norm.cdf(-d2) - S0 * norm.cdf(-d1)
    else:
        return None
    return price

def calculate_greeks(S0, K, T, r, sigma, option_type):
    epsilon = 0.01
    sig_nudge = 0.001
    r_nudge = 0.0001

    P = bsm_price(S0, K, T, r, sigma, option_type)
    P_up = bsm_price(S0 + epsilon, K, T, r, sigma, option_type)
    P_down = bsm_price(S0 - epsilon, K, T, r, sigma, option_type)
    delta = (P_up - P_down) / (2 * epsilon)
    
    P_sig_up = bsm_price(S0, K, T, r, sigma + sig_nudge, option_type)
    vega = (P_sig_up - P) / (sig_nudge * 100)

    gamma = (P_up - 2*P + P_down) / (epsilon**2)
    
    P_r_up = bsm_price(S0, K, T, r + r_nudge, sigma, option_type)
    rho = (P_r_up - P) / (r_nudge * 100)

    return delta, gamma, vega, rho