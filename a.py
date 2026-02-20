import streamlit as st 
import numpy as np 
import pandas as pd

# Basic Header info
st.title("Hello")
st.write("This is your first Streamlit app")
st.text("Now start")

# User Input Section
name = st.text_input("Enter name")
if st.button("submit"):
    # Corrected the f-string to actually use the 'name' variable
    st.success(f"Hello, {name}!")

# Data Visualization
df = pd.DataFrame(np.random.randn(10, 2), columns=['A', 'B'])
st.line_chart(df)
st.bar_chart(df)

# Sidebar and Media
st.sidebar.title("Navigation")

# Displaying an Image
st.image("https://thumbs.dreamstime.com/b/green-trees-alley-soft-sunlight-peaceful-nature-landscape-scenic-mediterranean-countryside-road-tranquil-summer-travel-view-tree-403925934.jpg?w=1200", caption="Sample")

# Displaying a Video
# Streamlit handles standard YouTube URLs directly!
st.video("https://www.youtube.com/watch?v=V9vuCByb6js")
# File uploading
uploaded_file = st.file_uploader("Upload a CSV", type="csv")
if uploaded_file is not None:
    df_uploaded = pd.read_csv(uploaded_file)
    st.dataframe(df_uploaded)

st.title("Text and Markdown Demo")
st.header("This is header")
st.subheader("This is subheader")

# Fixed markdown syntax
st.markdown("**Bold**, *Italic*, `code`, [Link](https://streamlit.io)")

# Fixed code block syntax
st.code("for i in range(5):\n    print(i)", language="python")

st.text_input("What is your name?")
st.text_area("Write Something...")
st.number_input("Pick a number", min_value=0, max_value=100)
st.slider("Choose a range", 0, 100)

# Fixed selectbox list items
st.selectbox("Select a fruit", ["Apple", "Mango", "Banana"])

st.multiselect("Choose toppings", ["Cheese", "Tomato", "Olives"])
st.radio("Pick one", ["Option A", "Option B"])
st.checkbox("I agree to the terms")

if st.checkbox("show details"):
    st.info("here are some more details")
options=st.radio("choose a view","show chart","show table")
if options=="show chart":
    st.write("chat would appear here")
else:
    st.write("table will be here")
    
with st.form("login_form"):
    username=st.text_input
