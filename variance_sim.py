"""Variance: two coin games with the same average, very different risk. All data is synthetic."""
import numpy as np
import matplotlib.pyplot as plt
from math import comb, sqrt

TOSSES, PATHS, SEED = 100, 100_000, 42
GAMES = {"Game A": (10, -8), "Game B": (101, -99)}        # (win, loss), fair coin

def stats(win, loss):
    ev = 0.5 * win + 0.5 * loss
    var = 0.5 * (win - ev) ** 2 + 0.5 * (loss - ev) ** 2
    return ev, var

def prob_behind(win, loss, n):
    return sum(comb(n, h) for h in range(n + 1) if h * win + (n - h) * loss < 0) / 2**n

rng = np.random.default_rng(SEED)
heads = rng.random((PATHS, TOSSES)) < 0.5
totals = {}
print(f"{'':8}{'EV/toss':>9}{'variance':>10}{'std dev':>9}{'EV x100':>9}{'sd x100':>9}{'sim mean':>10}{'sim sd':>8}{'P(behind)':>11}")
for name, (w, l) in GAMES.items():
    ev, var = stats(w, l)
    pnl = np.where(heads, w, l).sum(axis=1)
    totals[name] = pnl
    print(f"{name:8}{ev:9.1f}{var:10.0f}{sqrt(var):9.1f}{ev*TOSSES:9.0f}{sqrt(var*TOSSES):9.0f}"
          f"{pnl.mean():10.1f}{pnl.std():8.0f}{prob_behind(w, l, TOSSES):11.1%}")

# Variance of independent plays adds, so the standard deviation grows with the square root of n
for n in (1, 4, 25, 100):
    _, v = stats(*GAMES["Game A"])
    print(f"Game A, {n:3d} tosses: mean {n:4d}, std dev {sqrt(n * v):6.1f}, mean / std dev {n / sqrt(n * v):.2f}")

# Estimating variance from a small sample: divide by n or by n - 1?
N_SMALL, TRIALS = 5, 200_000
true_var = stats(*GAMES["Game A"])[1]
sample = np.where(rng.random((TRIALS, N_SMALL)) < 0.5, 10, -8)
ss = ((sample - sample.mean(axis=1, keepdims=True)) ** 2).sum(axis=1)
by_n, by_n1 = (ss / N_SMALL).mean(), (ss / (N_SMALL - 1)).mean()
print(f"\nSample of {N_SMALL} tosses, true variance {true_var:.0f}: divide by n -> {by_n:.1f} "
      f"({by_n / true_var:.0%} of truth), divide by n-1 -> {by_n1:.1f} ({by_n1 / true_var:.0%})")

BG, INK, MUTED, BLUE, ORANGE = "#0B1220", "#F4F6FB", "#A9B6CF", "#3987e5", "#d95926"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "text.color": INK,
    "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": "#33415E",
    "axes.spines.top": False, "axes.spines.right": False, "font.size": 13})
fig, (a, b) = plt.subplots(2, 1, figsize=(8, 10), dpi=135)
fig.suptitle("Variance: simulated case study", fontsize=20, fontweight="bold")
bins = np.linspace(-3500, 3500, 71)
for name, colour in (("Game B", ORANGE), ("Game A", BLUE)):
    sd = totals[name].std()
    a.hist(totals[name], bins=bins, weights=np.full(PATHS, 100 / PATHS), color=colour, alpha=0.9,
           label=f"{name} (win {GAMES[name][0]}, lose {-GAMES[name][1]}): std dev ${sd:,.0f}")
a.set(title=f"Total P&L after {TOSSES} tosses, same average (+${100})", xlabel="P&L ($)",
      ylabel="Share of players per bin (%)")
a.legend(frameon=False, fontsize=11, loc="upper left")
bars = b.bar(["True\nvariance", "Divide by n", "Divide by n - 1"], [true_var, by_n, by_n1],
             color=[MUTED, ORANGE, BLUE], width=0.55)
b.bar_label(bars, fmt="%.0f", padding=4, color=INK)
b.set(title=f"Average estimate of variance from {N_SMALL} tosses", ylabel="Variance ($²)")
b.margins(y=0.2)
fig.tight_layout()
fig.savefig("variance.png")
