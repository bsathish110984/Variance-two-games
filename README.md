# Variance: two games, same average, very different risk

A **simulated teaching case**. Two fair-coin games have the same expected value (+$1 per toss) but different spread. Variance tells them apart. All data is synthetic.

![Distribution of results and variance estimators](variance.png)

## The games
- **Game A:** win $10 on heads, lose $8 on tails
- **Game B:** win $101 on heads, lose $99 on tails

## Results (100 tosses, 100,000 simulated players, seed 42)
| | Game A | Game B |
|---|---|---|
| Expected value per toss | +$1 | +$1 |
| Variance per toss | 81 | 10,000 |
| Std dev per toss | $9 | $100 |
| Std dev after 100 tosses (theory / simulated) | $90 / $90 | $1,000 / $998 |
| Mean after 100 tosses (simulated) | $100.5 | $105.5 |
| Chance of being behind after 100 tosses (exact) | 13.6% | 46.0% |

## Variance adds up, standard deviation does not
For independent tosses the variance of the total is n times the variance of one toss, so the standard deviation grows with the square root of n while the mean grows with n.

| Tosses | 1 | 4 | 25 | 100 |
|---|---|---|---|---|
| Game A: mean / std dev | 0.11 | 0.22 | 0.56 | 1.11 |

## A common small-sample mistake
From 5 tosses, dividing the squared deviations by n gives an average estimate of 64.8, which is 80% of the true 81. Dividing by n - 1 gives 80.9. The n - 1 version is unbiased for variance.

## Run it
```bash
pip install -r requirements.txt
python variance_sim.py
```

## Limits
Fair coin, independent tosses, fixed stakes, no costs. Real returns are not coin tosses: their variance changes over time and their tails are fatter.

## Possible extensions
Covariance and portfolio variance, volatility that changes over time, confidence intervals for the estimate.

*For learning purposes, not financial advice.*
