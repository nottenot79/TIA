import streamlit as st
from sidebar import setup_sidebar

st.set_page_config(page_title="TP1 - Lab Work", layout="wide")

# Call the shared function to render the sidebar
setup_sidebar()

st.markdown("# TP1 - Lab Work")
st.markdown("### Click an exercise below to navigate:")

# To keep the buttons on the main page working, define the list here 
# or import it from sidebar.py if you want to be truly centralized.
# For simplicity, keep it in sidebar.py and import it:

from sidebar import get_exercises
exercises = get_exercises()

for label, page in exercises:
    if st.button(label):
        st.switch_page(page)
