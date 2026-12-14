
import streamlit as st




st.title("My First Streamlit App")
st.write("Welcome to my page.")
st.write("This app was built with Streamlit.")


st.markdown("**Bold**, *italic*, and `code` all work here.")




st.write("Streamlit can display all kinds of Python objects.")
st.write({"course": "CST1510", "week": 11})
st.write(["Python", "Streamlit", "Dashboard"])




st.write("This is the first line.")
st.write("This line appears directly below it.")




st.write("Users can explore this dashboard in a web browser.")



import streamlit as st




st.title("My First Streamlit App")
st.write("Welcome to my page.")
st.write("This app was built with Streamlit.")



st.markdown("**Bold**, *italic*, and `code` all work here.")




st.write("Streamlit can display all kinds of Python objects.")
st.write({"course": "CST1510", "week": 11})
st.write(["Python", "Streamlit", "Dashboard"])



st.write("This is the first line.")
st.write("This line appears directly below it.")




st.write("Users can explore this dashboard in a web browser.")



import streamlit as st



name = st.text_input("jay narolkar")
count = st.slider("Threshold", 0, 100, 50)
choice = st.selectbox("Type", ["router", "switch", "access point"])

st.write(f"You picked: {choice}")
st.write(f"Threshold is {count}")




if st.button("Scan now"):
    st.write("Scanning...")




if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1

st.write("Total clicks:", st.session_state.count)
import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby"],
    "open_issues": [12, 3, 0],
    "status": ["WARNING", "OK", "OK"],
})


st.dataframe(df)



st.table(df.head(2))



st.metric("Devices online", 11, delta=-1)




st.success("All systems normal")
st.warning("1 device needs attention")
st.error("Firewall unreachable")


# 
import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby", "Router-B"],
    "type": ["router", "switch", "access point", "router"],
    "open_issues": [12, 3, 0, 45],
})



options = ["all"] + sorted(df["type"].unique())
chosen_type = st.selectbox("Type", options)



if chosen_type != "all":
    filtered = df[df["type"] == chosen_type]
else:
    filtered = df

st.dataframe(filtered)
st.metric("Showing", len(filtered))




threshold = st.slider("Minimum open issues", 0, 50, 0)
above_threshold = df[df["open_issues"] >= threshold]
st.write(f"{len(above_threshold)} device(s) with {threshold}+ open issues")




show_only_flagged = st.checkbox("Show only devices with issues")
if show_only_flagged:
    st.dataframe(df[df["open_issues"] > 0])
else:
    st.dataframe(df)




survey_df = pd.DataFrame({"category": ["bug", "feature", "bug"], "score": [2, 5, 3]})
chosen_category = st.selectbox("Category", ["all"] + sorted(survey_df["category"].unique()))
category_filtered = survey_df if chosen_category == "all" else survey_df[survey_df["category"] == chosen_category]
st.metric("Average score", category_filtered["score"].mean())              # AI / Data Science





import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=10),
    "city": ["Leeds", "York"] * 5,
    "sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17],
})

st.title("Sales")


cities = sorted(df["city"].unique())
chosen = st.multiselect("Cities", cities, default=cities)
minimum = st.number_input("Minimum sales", min_value=0, value=0, step=1)

filtered = df[df["city"].isin(chosen) & (df["sales"] >= minimum)]
st.metric("Rows shown", len(filtered))

if filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.line_chart(filtered.set_index("day")["sales"])
    st.dataframe(filtered, hide_index=True)




