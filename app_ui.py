import streamlit as st
import pickle

model=pickle.load(open("model.pkl","rb"))

st.title("Salary Prediction APP")

exp=st.number_input("Enter Experience",min_value=0,max_value=20,value=1)
if st.button("Predict"):
    result=model.predict([[exp]])
    st.write(f"Predicted Salary:{int(result[0])}")