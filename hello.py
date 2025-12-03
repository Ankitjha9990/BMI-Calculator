import streamlit as st
weight = st.number_input('Enter your weight in Kg')
height = st.number_input('Enter your height in mtr')

if st.button('Calculate'):
    bmi = weight/(height**2)
    bmi_n = round(bmi,2)
    st.write(f'Your calculated BMI is {bmi}')

