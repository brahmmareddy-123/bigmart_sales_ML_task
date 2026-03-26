import streamlit as st
import numpy as np
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))

st.title("🛒 BigMart Sales Prediction App")

st.write("Enter product details to predict sales")

# Inputs
item_weight = st.number_input("Item Weight", min_value=0.0, value=10.0)
item_visibility = st.number_input("Item Visibility", min_value=0.0, value=0.05)
item_mrp = st.number_input("Item MRP", min_value=0.0, value=100.0)

outlet_est_year = st.number_input("Outlet Establishment Year", min_value=1985, max_value=2025, value=2000)

# Dropdowns (adjust based on your encoding)
item_fat_content = st.selectbox("Item Fat Content", ["Low Fat", "Regular"])
outlet_size = st.selectbox("Outlet Size", ["Small", "Medium", "High"])
outlet_location = st.selectbox("Outlet Location", ["Tier 1", "Tier 2", "Tier 3"])
outlet_type = st.selectbox("Outlet Type", [
    "Supermarket Type1", "Supermarket Type2",
    "Supermarket Type3", "Grocery Store"
])

# Encoding (update if your notebook used different encoding)
fat_map = {"Low Fat": 0, "Regular": 1}
size_map = {"Small": 0, "Medium": 1, "High": 2}
location_map = {"Tier 1": 0, "Tier 2": 1, "Tier 3": 2}
type_map = {
    "Supermarket Type1": 0,
    "Supermarket Type2": 1,
    "Supermarket Type3": 2,
    "Grocery Store": 3
}

# Convert inputs
input_data = np.array([[
    item_weight,
    item_visibility,
    item_mrp,
    outlet_est_year,
    fat_map[item_fat_content],
    size_map[outlet_size],
    location_map[outlet_location],
    type_map[outlet_type]
]])

# Prediction
if st.button("Predict Sales"):
    prediction = model.predict(input_data)
    st.success(f"Estimated Sales: ₹ {prediction[0]:,.2f}")