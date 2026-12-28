# Week 4 – Report and Demo

## Project: Machine Learning Based Standard Cell Delay Predictor

### Overview
This project develops a machine learning tool to predict standard cell propagation delay using input slew, output load, cell type, and timing type.

### Dataset
- Source: SKY130 HD Standard Cell Library
- Total samples: 131,516
- Unique cells: 414
- Timing types: Rise and Fall

### Model
- Algorithm: Histogram-based Gradient Boosting Regressor
- Input features: Cell, timing type, input slew, output load
- Training samples: 103,984
- Testing samples: 27,532
- Train/test separation: Unseen slew/load combinations

### Model Performance

| Metric | Result |
|---|---:|
| MAE  | 94.8 ps |
| RMSE | 140.1 ps |
| MAPE | 62.0715% |

MAPE is affected by delay values close to zero. The test dataset contains 1,455 values with absolute delay below 0.05. Therefore, MAE and RMSE are emphasized.

### Application
A Streamlit application allows users to:
1. Select a standard cell.
2. Select rise or fall timing.
3. Enter input slew.
4. Enter output load.
5. Obtain a predicted delay.

### Files
- `app.py` – Streamlit prediction application
- `delay_model.joblib` – Trained machine learning pipeline
- `app_config.json` – Supported cells and timing types
- `requirements.txt` – Required Python packages
- `report.pdf` – Technical project report

### Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application from the repository root:

```bash
streamlit run week4/app.py
```

### Limitations
- Predictions are estimates, not replacements for sign-off timing analysis.
- Accuracy may vary across cells and timing conditions.
- Predictions outside the training slew/load ranges may be less reliable.
- MAPE is sensitive to values close to zero.

### Demo
Demo video: Watch the project demonstration on YouTube.
https://youtu.be/LbuL-6As2_M?si=ETHeKGNBPmsxjQUt

### Deployment
Live application: https://hvn-codes-gate-delay-predictor-week4app-oxluiq.streamlit.app/
