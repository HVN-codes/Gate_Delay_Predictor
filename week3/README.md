# Week 3 – Train and Compare

## Project Overview

This project focuses on predicting standard-cell propagation delay using machine learning regression models and comparing their performance against traditional bilinear interpolation.

The experiment uses timing data extracted from SKY130 HD Liberty files in Week 2.

## Objectives

- Understand regression models and error metrics.
- Prepare training and testing datasets.
- Train three machine learning regression models.
- Implement bilinear interpolation as a baseline.
- Compare prediction accuracy.
- Visualize prediction errors.

## Dataset Details

- **Technology:** SKY130 HD
- **Cell:** `sky130_fd_sc_hd__a2111o_1`
- **Timing type:** Fall
- **Number of timing arcs:** 5
- **Grid per timing arc:** 7 × 7
- **Training points:** 225
- **Testing points:** 20

The input features are slew, load and timing arc ID. The target variable is propagation delay.

## Models Implemented

1. Linear Regression
2. Random Forest Regressor
3. Gradient Boosting Regressor
4. Bilinear Interpolation (baseline)

## Evaluation Metrics

The following metrics are used:

- **MAE (Mean Absolute Error):** Measures the average absolute difference between actual and predicted delays.
- **RMSE (Root Mean Squared Error):** Gives greater weight to larger prediction errors.
- **MAPE (Mean Absolute Percentage Error):** Measures prediction error as a percentage.

MAE and RMSE are reported in picoseconds (ps).

## Model Comparison Results

| Method | MAE (ps) | RMSE (ps) | MAPE (%) |
|---|---:|---:|---:|
| Gradient Boosting | 6.565 | 8.101 | 1.402 |
| Bilinear Interpolation | 9.800 | 11.294 | 1.999 |
| Random Forest | 20.720 | 24.699 | 4.331 |
| Linear Regression | 31.103 | 37.871 | 6.808 |

## Key Observations

- Gradient Boosting achieved the lowest prediction error.
- Bilinear interpolation performed better than Random Forest and Linear Regression.
- Gradient Boosting achieved approximately 33% lower MAE than bilinear interpolation.
- Linear Regression produced the highest prediction error.

## Error Visualization

The `error_plots.png` file contains two visualizations:

1. Absolute prediction error for each test point.
2. MAE comparison across all four methods.

These plots help visualize the differences in prediction accuracy.

## How to Run

### Requirements

- Python 3
- pandas
- NumPy
- Matplotlib
- scikit-learn

### Execution Instructions

1. Open `train_models.ipynb` in Google Colab.
2. Upload the Week 2 `dataset.csv` when prompted.
3. Execute all notebook cells sequentially from top to bottom.
4. The notebook explores the dataset and prepares training and testing points.
5. It trains the three regression models.
6. It calculates bilinear interpolation predictions.
7. It evaluates all four methods using MAE, RMSE and MAPE.
8. It generates and saves the error plots as `error_plots.png`.

## Validation and Testing

The notebook includes checks for:

- Dataset dimensions and missing values.
- Unique slew and load values.
- Timing arc count and grid dimensions.
- Training and testing sample counts.
- Availability of surrounding grid points for interpolation.
- Successful training of all three regression models.
- Prediction error calculation for all four methods.

## Repository Structure

```text
week3/
├── README.md
├── train_models.ipynb
├── comparison.md
└── error_plots.png
```

## Conclusion

Gradient Boosting achieved the best performance, with an MAE of 6.565 ps and an RMSE of 8.101 ps.

It outperformed bilinear interpolation on the selected held-out timing points, demonstrating the potential of machine learning for standard-cell delay prediction.

**Scope:** These results are based on five timing arcs from one cell and one timing type. They should not be interpreted as performance across the entire SKY130 dataset.
