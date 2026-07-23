import streamlit as st
import pandas as pd
import numpy as np
import pickle
import joblib

from medicine_db import get_recommendation

st.set_page_config(page_title="Personalized Healthcare Recommendation System",
                    page_icon="🏥", layout="centered")

# ---------------------------------------------------------------------------
# Load model artifacts (trained in Healthcare_Recommendation_System.ipynb)
# ---------------------------------------------------------------------------
@st.cache_resource
def load_artifacts():
    model = joblib.load('best_model.pkl')
    with open('disease_encoder.pkl', 'rb') as f:
        disease_encoder = pickle.load(f)
    with open('feature_cols.pkl', 'rb') as f:
        feature_cols = pickle.load(f)
    df = pd.read_csv('Cleaned_Dataset.csv')
    return model, disease_encoder, feature_cols, df


model, disease_encoder, feature_cols, df = load_artifacts()

age_mean, age_std = df['age'].mean(), df['age'].std()
bp_mean, bp_std = df['blood_pressure'].mean(), df['blood_pressure'].std()
chol_mean, chol_std = df['cholesterol_level'].mean(), df['cholesterol_level'].std()

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
st.title("🏥 Personalized Healthcare & Medicine Recommendation System")
st.caption("Enter your symptoms and vitals below to get a probable diagnosis, "
           "risk assessment, and recommended medicines & self-care advice.")
st.warning("⚕️ This tool is for **educational/demo purposes only** and is NOT a substitute "
           "for professional medical advice, diagnosis, or treatment.")

# ---------------------------------------------------------------------------
# Sidebar inputs
# ---------------------------------------------------------------------------
st.sidebar.header("Patient Details")
age = st.sidebar.slider("Age", 1, 100, 30)
gender = st.sidebar.radio("Gender", ["Male", "Female"])
blood_pressure = st.sidebar.selectbox("Blood Pressure", ["Low", "Normal", "High"], index=1)
cholesterol = st.sidebar.selectbox("Cholesterol Level", ["Low", "Normal", "High"], index=1)

st.sidebar.header("Symptoms")
fever = st.sidebar.checkbox("Fever")
cough = st.sidebar.checkbox("Cough")
fatigue = st.sidebar.checkbox("Fatigue")
breathing = st.sidebar.checkbox("Difficulty Breathing")

bp_map = {"Low": 0, "Normal": 1, "High": 2}
chol_map = {"Low": 0, "Normal": 1, "High": 2}

predict_btn = st.sidebar.button("🔍 Predict", use_container_width=True)

# ---------------------------------------------------------------------------
# Prediction logic
# ---------------------------------------------------------------------------
if predict_btn:
    bp_val = bp_map[blood_pressure]
    chol_val = chol_map[cholesterol]

    input_dict = {
        'fever': int(fever), 'cough': int(cough), 'fatigue': int(fatigue),
        'difficulty_breathing': int(breathing), 'age': age,
        'gender': 1 if gender == "Male" else 0,
        'blood_pressure': bp_val, 'cholesterol_level': chol_val,
        'age_scaled': (age - age_mean) / age_std,
        'bp_scaled': (bp_val - bp_mean) / bp_std,
        'chol_scaled': (chol_val - chol_mean) / chol_std,
        'outcome_variable': 1,
        'risk_level_enc': 1,
    }
    input_df = pd.DataFrame([input_dict])[feature_cols]

    proba = model.predict_proba(input_df)[0]
    top_idx = np.argsort(proba)[-5:][::-1]
    top_predictions = [(disease_encoder.classes_[i], round(proba[i] * 100, 2)) for i in top_idx]
    predicted_disease = top_predictions[0][0]

    symptom_count = int(fever) + int(cough) + int(fatigue) + int(breathing)
    if symptom_count >= 3 and (age > 60 or bp_val == 2):
        risk = "High"
    elif symptom_count >= 2:
        risk = "Medium"
    else:
        risk = "Low"

    rec = get_recommendation(predicted_disease)

    # ---------------- Results ----------------
    st.divider()
    st.subheader("🩺 Prediction Result")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Most Likely Condition", predicted_disease, f"{top_predictions[0][1]}% confidence")
    with col2:
        risk_color = {"Low": "🟢", "Medium": "🟡", "High": "🔴"}
        st.metric("Risk Level", f"{risk_color[risk]} {risk}")

    st.markdown("#### Top 5 Probable Conditions")
    top_df = pd.DataFrame(top_predictions, columns=["Disease", "Confidence (%)"])
    st.bar_chart(top_df.set_index("Disease"))
    st.dataframe(top_df, use_container_width=True, hide_index=True)

    st.markdown("#### 💊 Recommended Medicines")
    for m in rec['medicines']:
        st.write(f"- {m}")

    st.markdown("#### 📋 Self-Care Advice")
    for a in rec['advice']:
        st.write(f"- {a}")

    if risk == "High":
        st.error("⚠️ High risk detected. Please consult a doctor as soon as possible.")

else:
    st.info("👈 Fill in your details in the sidebar and click **Predict** to get started.")

st.divider()
st.caption("Personalized Healthcare & Medicine Recommendation System | "
           "Built with scikit-learn + Streamlit | Academic Project")
