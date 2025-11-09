"""
binomial_plot.py
----------------
Visualizes the binomial probability distribution for returning customers
after a 15% campaign lift.
"""

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import binom
import os

def plot_binomial_distribution(p_rate: float, save_path: str = "../visualizations/binomial_distribution_returning_customers.png"):
    n = 500
    p = min(p_rate * 1.15, 1.0)
    x = np.arange(0, n + 1)
    pmf = binom.pmf(x, n, p)

    plt.figure(figsize=(10, 4))
    plt.bar(x, pmf, alpha=0.7, color='steelblue', label='Probability')
    plt.axvline(100, color='red', linestyle='--', label='Target: 100 sales')
    plt.title(f"Binomial Distribution (n={n}, p={p:.3f}) — Returning Customers")
    plt.xlabel("Number of Sales")
    plt.ylabel("Probability")
    plt.legend()
    plt.tight_layout()

    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    plt.savefig(save_path, dpi=150)
    plt.close()
    print(f"📊 Plot saved at: {save_path}")
