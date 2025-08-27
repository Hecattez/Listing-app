import streamlit as st
import functions
import time

names = functions.get_names()

st.title('Excommunicado in effect')
st.subheader(time.strftime("%b %d, %Y %H:%M:%S"))
st.write("Compensation will be provided no later than one business day after notification.")

for name in names:
    st.checkbox(name)

st.text_input(label="", placeholder="Add an Excommunicado")