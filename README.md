# SPTA Project: Modelling Hourly Temperature

## About

This project models **hourly air temperature** as a signal in three stages and measures the mean, variance and autocorrelation of each:

1. **Deterministic model:** a smooth daily cycle (25 °C average, ±6 °C swing, peak at 3 PM)
2. **White noise:** the same cycle plus independent random noise (σ = 1.5 °C)
3. **Correlated noise:** the same cycle plus AR(1) noise (φ = 0.8), where each hour's disturbance remembers the previous one

The simulated record has 720 hourly samples (30 days). A fixed random seed (42) makes the results the same on every run.

## Results

| Signal | Mean (°C) | Variance (°C²) | r(1) | r(24) |
| --- | --- | --- | --- | --- |
| Deterministic | 25.000 | 18.000 | 0.965 | 0.967 |
| + white noise | 24.985 | 20.538 | 0.859 | 0.867 |
| + correlated noise | 25.398 | 19.950 | 0.948 | 0.858 |
| White noise only | −0.015 | 2.186 | −0.029 | −0.005 |
| Correlated noise only | 0.398 | 2.284 | 0.809 | −0.026 |

![Plots of the three signals and their autocorrelations](spta_plots.png)

*Left: the signal (first 5 days). Middle: its autocorrelation. Right: the autocorrelation of the noise alone. Rows: deterministic, white noise, correlated noise.*

## Conclusion

The **correlated noise model looks most like real temperature**:

- Air, ground and buildings heat and cool slowly (thermal inertia), so one hour is related to the next.
- Its noise has r(1) ≈ 0.81 and fades gradually, while white noise has r(1) ≈ 0.
- It drifts smoothly around the daily curve instead of jumping sharply every hour.
- The deterministic model is too perfect, since every day is identical.

**Limitations:** no seasonal trend, no sudden events such as rain, and it was not compared with measured data.

## How to run

```
pip install numpy matplotlib
python3 spta_temperature.py
```

This prints the results table, shows the plots, and saves them as `spta_plots.png` next to the script.

## Files

- `spta_temperature.py`: the full program
- `spta_plots.png`: the output figure
