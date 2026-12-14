"""
pages/1_Second_page.py - a second page. It can read what the home page stored in session_state.
"""

import streamlit as st

st.set_page_config(page_title="Second page")
st.title("Second page")

# Block the rest of the page until at least one visit has been counted
if st.session_state.get("visits", 0) <= 0:
    st.info("Go to the home page and press the button first.")
    st.stop()

st.write("Visits counted on the home page:", st.session_state["visits"])

