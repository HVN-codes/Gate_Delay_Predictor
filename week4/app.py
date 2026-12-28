import streamlit as st
import pandas as pd
import joblib
import json
from pathlib import Path

# Load model and configuration
BASE_DIR = Path(__file__).parent

model = joblib.load(BASE_DIR / "delay_model.joblib")

with open(BASE_DIR / "app_config.json", "r") as file:
    config = json.load(file)

# Page configuration
st.set_page_config(
    page_title="Gate Delay Predictor",
    page_icon="⚡",
    layout="centered"
)

st.title("⚡ Standard Cell Delay Predictor")

st.write(
    "Predict standard cell propagation delay "
    "using a machine learning model."
)

st.info(
    "This tool supports 414 SKY130 standard cells "
    "with rise and fall timing types."
)

# User inputs
st.subheader("Enter Timing Parameters")

cell = st.selectbox(
    "Select Standard Cell",
    config["cells"]
)

timing_type = st.selectbox(
    "Select Timing Type",
    config["timing_types"]
)

slew = st.number_input(
    "Input Slew",
    min_value=0.0,
    value=0.01,
    format="%.6f"
)

load = st.number_input(
    "Output Load",
    min_value=0.0,
    value=0.0005,
    format="%.6f"
)

# Prediction
if st.button("Predict Delay"):
    input_data = pd.DataFrame([{
        "cell": cell,
        "timing_type": timing_type,
        "slew": slew,
        "load": load
    }])

    prediction = model.predict(input_data)[0]

    st.success("Prediction completed!")

    st.metric(
        label="Predicted Delay (dataset units)",
        value=f"{prediction:.6f}"
    )

    st.caption(
        "Predictions outside the training data range "
        "may be less reliable."
    )

st.divider()

st.caption("Altrion 4-Week Cohort | Week 4 Project")
