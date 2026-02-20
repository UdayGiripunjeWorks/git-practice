import streamlit as st
import numpy as np
import pandas as pd

# Basic Header info
st.title("Hello")
st.write("This is your first Streamlit app")
st.text("Now start")

# User Input Section
name = st.text_input("Enter name")
if st.button("Submit"):
    st.success(f"Hello, {name}!")

# Data Visualization
df = pd.DataFrame(np.random.randn(10, 2), columns=['A', 'B'])
st.line_chart(df)
st.bar_chart(df)

# Sidebar
st.sidebar.title("Navigation")

# Displaying an Image
st.image(
    "https://thumbs.dreamstime.com/b/green-trees-alley-soft-sunlight-peaceful-nature-landscape-scenic-mediterranean-countryside-road-tranquil-summer-travel-view-tree-403925934.jpg?w=1200",
    caption="Sample"
)

# Displaying a Video
st.video("https://www.youtube.com/watch?v=V9vuCByb6js")

# File Uploading
uploaded_file = st.file_uploader("Upload a CSV", type="csv")
if uploaded_file is not None:
    df_uploaded = pd.read_csv(uploaded_file)
    st.dataframe(df_uploaded)

# Text and Markdown Demo
st.title("Text and Markdown Demo")
st.header("This is header")
st.subheader("This is subheader")
st.markdown("**Bold**, *Italic*, `code`, [Link](https://streamlit.io)")
st.code("for i in range(5):\n    print(i)", language="python")

# Input Widgets
st.text_input("What is your name?")
st.text_area("Write Something...")
st.number_input("Pick a number", min_value=0, max_value=100)
st.slider("Choose a range", 0, 100)
st.selectbox("Select a fruit", ["Apple", "Mango", "Banana"])
st.multiselect("Choose toppings", ["Cheese", "Tomato", "Olives"])
st.radio("Pick one", ["Option A", "Option B"])
st.checkbox("I agree to the terms")

if st.checkbox("Show details"):
    st.info("Here are some more details")

# Corrected Radio Button Section
options = st.radio("Choose a view", ["Show chart", "Show table"])
if options == "Show chart":
    st.write("Chart would appear here")
else:
    st.write("Table will be here")

# Form Section (Corrected)
with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submit_button = st.form_submit_button("Login")

    if submit_button:
        st.success(f"Welcome, {username}!")
