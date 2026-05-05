import streamlit as st
import pickle
import json
import numpy as np

# Load model
model=pickle.load(open('house_price_prediction.pkl','rb'))

#  Load Columns
with open('columns.json','r') as f:
    data_columns=json.load(f)['data_columns']

st.title("🏠 House Price Prediction")

# Input
sqft=st.number_input("Total Sqft")
bath = st.number_input("Bathrooms")
balcony = st.number_input("Balcony")
bhk = st.number_input("BHK")

location=st.selectbox("Location",[col.replace("location_","")for col in data_columns if "location_" in col])
area_type=st.selectbox("Area Type",[col.replace("area_type_","")for col in data_columns if "area_type_" in col])
availability=st.selectbox("Acailability",["Ready","Not Ready"])

# Prediction
if st.button("Predict Price"):
    x=np.zeros(len(data_columns))

    # numeric features
    x[data_columns.index('total_sqft')]=sqft
    x[data_columns.index('bath')]=bath
    x[data_columns.index('balcony')]=balcony
    x[data_columns.index('bhk')]=bhk
    x[data_columns.index('availability')]=1 if availability=="Ready" else 0

    # location
    loc_col="location_"+location
    if loc_col in data_columns:
        x[data_columns.index(loc_col)]=1

    # area type
    area_col="area_type_"+area_type
    if area_col in data_columns:
        x[data_columns.index(area_col)]=1

    prediction=model.predict([x])[0]

    st.success(f"Estimation Price: ₹ {round(prediction,2)} Lakhs")