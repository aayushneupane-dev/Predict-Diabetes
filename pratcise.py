import streamlit as st 

st.title('Python Data Science')
st.write('Build a streamlit application')
st.header('Display anything')

st.image('prediction.jpeg')
st.button('Predict')
st.radio('Gender', ['Male', 'Female'])
st.selectbox('Pick your option', ['Water', 'Juice', 'Soft Drinks'])
st.multiselect('Choose a planet', ['Earth', 'Mars', 'Jupiter', 'Saturn'])
st.select_slider('Pick a mark', ['Bad', 'Good', 'Excellent'])
st.number_input('Enter number', 0, 100,20)
st.balloons()
st.success('Congratulations')
st.error('Warnings')
st.warning('Out')
