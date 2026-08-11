import streamlit as st
import pandas as pd
import joblib

model=joblib.load('model/random_forest_model.pkl')
encoders = joblib.load('model/label_encoders.pkl')
feature_columns = joblib.load('model/feature_columns.pkl')

st.title(" 🔒 Network Anomoly Detector")
st.write("### Model Accuracy : 99.98%")
st.write("Apna Network Traffic Data Enter kro — model predict karega!")

st.write("---")
st.write("## 🔍 Live Traffic Prediction")

duration=st.number_input("Duration",min_value=0,value=0)
protocol = st.selectbox("Protocol Type", list(encoders['protocol_type'].classes_))
service = st.selectbox("Service", list(encoders['service'].classes_))
flag = st.selectbox("Flag", list(encoders['flag'].classes_))
src_bytes=st.number_input("Source Bytes",min_value=0,value=0)
dst_bytes=st.number_input("Destination Bytes",min_value=0,value=0)
count = st.number_input("Count (connections to same host)", min_value=0, value=1)
same_srv_rate = st.slider("Same Service Rate", 0.0, 1.0, 1.0)
logged_in = st.selectbox("Logged In ", [1, 0])

if st.button(" 🔍 Predict"):
    row = {col: 0 for col in feature_columns}
    row['duration'] = duration
    row['protocol_type'] = encoders['protocol_type'].transform([protocol])[0]
    row['service'] = encoders['service'].transform([service])[0]
    row['flag'] = encoders['flag'].transform([flag])[0]
    row['src_bytes'] = src_bytes
    row['dst_bytes'] = dst_bytes
    row['count'] = count
    row['same_srv_rate'] = same_srv_rate
    row['logged_in'] = logged_in

    input_data = pd.DataFrame([row], columns=feature_columns)
    prediction = model.predict(input_data)


    if prediction[0]==0:
        st.success(" ✅ Normal Traffic!")

    else:
        st.error(" 🚨 ATTACK DETECTED!")                        
