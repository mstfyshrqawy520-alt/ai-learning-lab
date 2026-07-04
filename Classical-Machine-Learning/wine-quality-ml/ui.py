import streamlit as st
import pickle
import numpy as np

# Page config
st.set_page_config(page_title="Wine Quality Predictor", page_icon="🍷", layout="centered")

# Load model and scaler
@st.cache_resource
def load_assets():
    model = pickle.load(open('wine_model.pkl', 'rb'))
    scaler = pickle.load(open('scaler.pkl', 'rb'))
    return model, scaler

model, scaler = load_assets()

st.title("🍷 Wine Quality Predictor")
st.markdown("Enter the chemical properties of the wine to predict its quality.")

with st.form("wine_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        fixed_acidity = st.number_input("Fixed Acidity", value=7.4)
        volatile_acidity = st.number_input("Volatile Acidity", value=0.7)
        citric_acid = st.number_input("Citric Acid", value=0.0)
        residual_sugar = st.number_input("Residual Sugar", value=1.9)
        chlorides = st.number_input("Chlorides", value=0.076)
        free_sulfur_dioxide = st.number_input("Free Sulfur Dioxide", value=11.0)
        
    with col2:
        total_sulfur_dioxide = st.number_input("Total Sulfur Dioxide", value=34.0)
        density = st.number_input("Density", value=0.9978)
        ph = st.number_input("pH", value=3.51)
        sulphates = st.number_input("Sulphates", value=0.56)
        alcohol = st.number_input("Alcohol", value=9.4)
        
    submit = st.form_submit_button("Predict Quality")

if submit:
    features = np.array([[
        fixed_acidity, volatile_acidity, citric_acid, residual_sugar,
        chlorides, free_sulfur_dioxide, total_sulfur_dioxide,
        density, ph, sulphates, alcohol
    ]])
    
    # Scale features
    scaled_features = scaler.transform(features)
    
    # Predict
    prediction = model.predict(scaled_features)[0]
    
    if prediction == 1:
        st.success("✅ This is a **Good Quality** wine!")
    else:
        st.error("❌ This wine is categorized as **Not Good Quality**.")

st.info("The model uses a Random Forest Classifier trained on the Wine Quality dataset.")
