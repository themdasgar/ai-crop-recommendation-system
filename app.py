from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "models" / "crop_model.joblib"
FEATURES = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]

st.set_page_config(page_title="AI Crop Recommendation", page_icon="🌱", layout="wide")
st.title("🌱 AI-Based Crop Recommendation System")

if not MODEL_PATH.exists():
    st.error("Model file not found. First run: python train_model.py")
    st.stop()

model = joblib.load(MODEL_PATH)

st.markdown("""
Enter soil nutrient and weather values to receive a machine-learning crop suggestion.
This is an educational demonstration, **not agronomic advice**. Validate results with
local agricultural experts and current local conditions before making farming decisions.
""")

with st.sidebar:
    st.header("Input conditions")
    n = st.number_input("Nitrogen (N)", min_value=0.0, max_value=150.0, value=90.0)
    p = st.number_input("Phosphorus (P)", min_value=0.0, max_value=150.0, value=42.0)
    k = st.number_input("Potassium (K)", min_value=0.0, max_value=250.0, value=43.0)
    temp = st.number_input("Temperature (°C)", min_value=0.0, max_value=50.0, value=25.0)
    humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=80.0)
    ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5)
    rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=500.0, value=200.0)
    submitted = st.button("Recommend crop", type="primary", use_container_width=True)

left, right = st.columns([1, 1])
with left:
    st.subheader("Entered conditions")
    input_df = pd.DataFrame([[n,p,k,temp,humidity,ph,rainfall]], columns=FEATURES)
    st.dataframe(input_df, use_container_width=True, hide_index=True)
with right:
    st.subheader("Model output")
    if submitted:
        prediction = model.predict(input_df)[0]
        probabilities = model.predict_proba(input_df)[0]
        classes = model.classes_
        ranking = sorted(zip(classes, probabilities), key=lambda x: x[1], reverse=True)[:3]
        st.success(f"Suggested crop: **{prediction.replace('_', ' ').title()}**")
        st.write("Top 3 model scores (not guaranteed real-world success probabilities):")
        for crop, score in ranking:
            st.write(f"{crop.replace('_',' ').title()} — {score:.1%}")
            st.progress(float(score))
    else:
        st.info("Enter values in the sidebar and click **Recommend crop**.")

st.divider()
st.subheader("About this project")
st.write("The baseline uses a Random Forest classifier trained on seven input features: N, P, K, temperature, humidity, pH and rainfall.")
st.warning("Dataset note: The included CSV is synthetic and generated for learning/demo purposes. It is not field-validated and must not be used to make actual crop-selection decisions.")
