import streamlit as st 
import numpy as np 

from predict import predict_diabetes

st.title('Diabetes Prediction App')
st.write('Input your data and check your diabetes')

Glucose = st.number_input('Enter Glucose level', 0, 400, 100)
dfp = st.number_input('Enter DFP', 0, 10, 0)
age = st.number_input('Enter Age', 20, 80, 50)

if st.button('Predict'):
  input_data = [[Glucose, dfp, age]]
  prediction = predict_diabetes(input_data)    #  Function call 
  
  print(prediction)
  #print(type(prediction))
  #if prediction[0]
  
  if prediction[0] == 0:
      st.success('No Diabetes', 'Yahoooo!')
      st.balloons()
  else:
    st.warning('Chances Of Diabetes, See Your Doctor')

