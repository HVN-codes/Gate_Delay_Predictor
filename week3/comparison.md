
# Model Comparison

## Objective
Compare three machine learning regression models against bilinear interpolation for predicting standard-cell delay.

## Dataset
- Source: SKY130 HD Liberty timing data
- Cell: sky130_fd_sc_hd__a2111o_1
- Timing type: Fall
- Timing arcs: 5
- Grid per arc: 7 × 7
- Training points: 225
- Testing points: 20

## Results

| Method | MAE (ps) | RMSE (ps) | MAPE (%) |
|---|---:|---:|---:|
| Gradient Boosting | 6.565 | 8.101 | 1.402 |
| Bilinear Interpolation | 9.800 | 11.294 | 1.999 |
| Random Forest | 20.720 | 24.699 | 4.331 |
| Linear Regression | 31.103 | 37.871 | 6.808 |

## Observations

1. Gradient Boosting achieved the lowest prediction error.
2. Bilinear interpolation performed better than Linear Regression and Random Forest.
3. Gradient Boosting achieved approximately 33% lower MAE than bilinear interpolation.
4. Linear Regression had the highest prediction error.

## Conclusion

Gradient Boosting performed best among the four evaluated methods on the selected held-out timing points.

The results demonstrate that machine learning can outperform bilinear interpolation for this timing-delay prediction experiment.
