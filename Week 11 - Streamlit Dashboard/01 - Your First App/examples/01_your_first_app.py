"""
YOUR FIRST APP
================
Not a script you run with `python` - a page you run with `streamlit run`.
Run:  streamlit run 01_your_first_app.py
"""

import streamlit as st

# --- 1. st.title, st.header, st.write - the basics ------------------


st.title("My First Streamlit App")
st.write("Welcome to my page.")
st.write("This app was built with Streamlit.")

# --- 2. Markdown works too ------------------------------------------

st.markdown("**Bold**, *italic*, and `code` all work here.")


# --- 3. st.write is the swiss-army display tool ----------------------
# It handles text, numbers, dicts, lists - almost anything - without you
# needing to pick a specific function.

st.write("Streamlit can display all kinds of Python objects.")
st.write({"course": "CST1510", "week": 11})
st.write(["Python", "Streamlit", "Dashboard"])


# --- 4. Every st.something() call draws one element, top to bottom -------
# Your script runs like a normal Python file, start to finish - each line
# that calls streamlit adds one more thing to the page, in order.

st.write("This is the first line.")
st.write("This line appears directly below it.")


# --- 5. Same idea, three fields ---------------------------------------------
# Same st.write() page, three audiences who never need to run any Python.

st.write("Users can explore this dashboard in a web browser.")


# --- TRY IT ------------------------------------------------------------------
# 1. Run this file with `streamlit run 01_your_first_app.py` and watch it
#    open in your browser.
# 2. Add your own st.title() and two st.write() calls below the existing ones.
# 3. Change some text and save the file - Streamlit offers to rerun. Try it.
