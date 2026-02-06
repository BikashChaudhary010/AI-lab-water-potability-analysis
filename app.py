import streamlit as st
import joblib

st.title('Lab: Water Potability Prediction')

# Load trained model
model = joblib.load('water_potability_model.pkl')

# Input fields (same order as dataset)
ph = st.number_input("Enter pH value")
hardness = st.number_input("Enter Hardness")
solids = st.number_input("Enter Solids")
chloramines = st.number_input("Enter Chloramines")
sulfate = st.number_input("Enter Sulfate")
conductivity = st.number_input("Enter Conductivity")
organic_carbon = st.number_input("Enter Organic Carbon")
trihalomethanes = st.number_input("Enter Trihalomethanes")
turbidity = st.number_input("Enter Turbidity")

# Prediction button
if st.button("Predict"):
    pred = model.predict([[ph, hardness, solids, chloramines, sulfate,
                            conductivity, organic_carbon,
                            trihalomethanes, turbidity]])[0]

    if pred == 1:
        st.success("Water is Drinkable (Potable)")
    else:
        st.error("Water is Not Drinkable (Not Potable)")
