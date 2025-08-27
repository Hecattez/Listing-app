import streamlit as st
from streamlit import checkbox, session_state

import functions
import time

names = functions.get_names()


def add_name():
    name = st.session_state['new_name'] + '\n'
    names.append(name)
    functions.write_names(names)


st.title('Excommunicado in effect')
st.subheader(time.strftime("%b %d, %Y %H:%M:%S"))
st.write("Compensation will be provided no later than one business day after notification.")

for index, name in enumerate(names):
    checkbox = st.checkbox(name, key=name)
    if checkbox:
        names.pop(index)
        functions.write_names(names)
        del session_state[name]
        st.rerun()

st.text_input(label="",
              placeholder="Add an Excommunicado",
              on_change=add_name, key='new_name')

st.session_state