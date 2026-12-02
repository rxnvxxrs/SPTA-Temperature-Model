import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)                      # same result on every run

# Time axis: hourly readings for 30 days
t = np.arange(24 * 30)

# 1. Deterministic model: mean 25 C, daily swing of +/-6 C, peak at 3 PM
d = 25 + 6 * np.sin(2 * np.pi * (t - 9) / 24)

# 2. White noise: independent samples, N(0, sigma^2)
sigma = 1.5
w = np.random.normal(0, sigma, len(t))

# 3. Correlated noise, AR(1): c[n] = phi*c[n-1] + e[n]
phi = 0.8
e = np.random.normal(0, sigma * np.sqrt(1 - phi**2), len(t))  # keeps variance = sigma^2
c = np.zeros(len(t))
c[0] = np.random.normal(0, sigma)
for n in range(1, len(t)):
    c[n] = phi * c[n - 1] + e[n]

signals = {"Deterministic": d, "With white noise": d + w, "With correlated noise": d + c}

# 4, 5, 6. Mean, variance, autocorrelation (written from the formulas)
def acf(x, max_lag=48):
    y = x - x.mean()
    return np.array([np.sum(y[:len(y) - k] * y[k:]) / np.sum(y * y)
                     for k in range(max_lag + 1)])

print(f"{'Model':24}{'Mean':>8}{'Var':>8}{'r(1)':>8}{'r(24)':>8}")
for name, x in signals.items():
    r = acf(x)
    print(f"{name:24}{x.mean():8.3f}{x.var():8.3f}{r[1]:8.3f}{r[24]:8.3f}")

print("\nNoise only (signal minus deterministic part)")
for name, x in {"White": w, "Correlated": c}.items():
    r = acf(x)
    print(f"{name:24}{x.mean():8.3f}{x.var():8.3f}{r[1]:8.3f}{r[24]:8.3f}")

# Plots: signal (first 5 days), its ACF, and the ACF of the noise alone
fig, ax = plt.subplots(3, 3, figsize=(15, 10))
for i, ((name, x), noise) in enumerate(zip(signals.items(), [None, w, c])):
    ax[i, 0].plot(t[:120], x[:120])
    ax[i, 0].set(title=name, xlabel="Hour", ylabel="Temp (C)")
    ax[i, 1].stem(acf(x), markerfmt=" ")
    ax[i, 1].set(title="ACF of signal", xlabel="Lag (hours)", ylim=(-1, 1.05))
    if noise is None:
        ax[i, 2].axis("off")
    else:
        ax[i, 2].stem(acf(noise), markerfmt=" ")
        ax[i, 2].set(title="ACF of noise only", xlabel="Lag (hours)", ylim=(-1, 1.05))
plt.tight_layout()
import os
plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "spta_plots.png"), dpi=110)
plt.show()
