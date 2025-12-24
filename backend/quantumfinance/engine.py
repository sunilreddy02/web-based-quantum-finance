import numpy as np
from itertools import combinations

def classical_markowitz(mu, Sigma, lam):
    n = len(mu)
    best_val = -1e18
    best_x = np.zeros(n)
    for i in range(n):
        x = np.zeros(n)
        x[i] = 1
        val = mu @ x - lam * (x @ Sigma @ x)
        if val > best_val:
            best_val = val
            best_x = x.copy()
    return best_x

def simulate_qaoa(mu, Sigma, k, lam, gamma, beta):
    n = len(mu)
    best_val = -1e18
    best_x = None

    mu_boost = mu * (1 + 0.1 * np.sin(gamma))
    Sigma_adj = Sigma * (1 - 0.05 * np.sin(beta))

    for combo in combinations(range(n), min(k,n)):
        x = np.zeros(n)
        x[list(combo)] = 1
        val = mu_boost @ x - lam * (x @ Sigma_adj @ x)
        if val > best_val:
            best_val = val
            best_x = x.copy()
    return best_x
