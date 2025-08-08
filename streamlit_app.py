import streamlit as st
import requests

st.set_page_config(page_title="House Price Predictor", layout="centered")

# -------------------------
# App title
# -------------------------
st.title("🏠 House Price Predictor")
st.markdown("Predict house prices based on area and number of bedrooms using a trained ML model.")

# -------------------------
# User Inputs
# -------------------------
area = st.number_input("Enter Area (in sqft):", min_value=100, max_value=10000, step=50)
bedrooms = st.selectbox("Number of Bedrooms:", [1, 2, 3, 4, 5])

# -------------------------
# API Prediction
# -------------------------
if st.button("Predict Price"):
    with st.spinner("Contacting prediction server..."):
        input_data = {
            "area": area,
            "bedrooms": bedrooms  # ✅ Match the API and model feature
        }

        try:
            response = requests.post("http://127.0.0.1:8000/predict/", json=input_data)
            if response.status_code == 200:
                predicted_price = response.json()["predicted_monthly_price"]
                st.success(f"🏷️ Estimated Price: ₹ {predicted_price:,.2f}")
            else:
                st.error(f"❌ API Error: {response.status_code}")
        except requests.exceptions.ConnectionError:
            st.error("❌ Cannot connect to FastAPI server. Make sure it's running at http://127.0.0.1:8000")
