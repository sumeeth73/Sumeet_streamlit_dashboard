import streamlit as st

st.title("Hello World")

if st.button("Click me"):
    st.write("Hello Friends, How are you? I am from India")

value = st.slider("Select a number",0,100)
st.write("Select Value:",value)