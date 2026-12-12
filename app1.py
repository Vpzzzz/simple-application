import pandas as pd
import plotly.express as px
import streamlit as st
from wordcloud import WordCloud

st.set_page_config(page_title="CSV Visualizer", page_icon="📊")
st.title("CSV Data Visualizer")

st.markdown(
    """
A simple web application that lets you upload a CSV file and visualize the data.

- Generate interactive charts for numerical and categorical columns.
- Generate word clouds for columns containing text.
- Explore the uploaded data through a simple, user-friendly interface.
"""
)

uploaded_file = st.file_uploader("Upload a CSV file", type="csv")
if uploaded_file is None:
    st.stop()  
df = pd.read_csv(uploaded_file)

numeric_cols = df.select_dtypes(include="number").columns.tolist()
categorical_cols = []
text_cols = []
for col in df.select_dtypes(exclude="number").columns:
    if df[col].nunique() <= 20:
        categorical_cols.append(col)
    else:
        text_cols.append(col)
st.header("Data")
st.write(f"{df.shape[0]} rows, {df.shape[1]} columns")
st.dataframe(df)

if numeric_cols:
    st.header("Numerical columns")
    col = st.selectbox("Column", numeric_cols, key="num")
    st.plotly_chart(px.histogram(df, x=col, template="plotly_white"))

if categorical_cols:
    st.header("Categorical columns")
    col = st.selectbox("Column", categorical_cols, key="cat")
    counts = df[col].value_counts().reset_index()
    counts.columns = [col, "count"]
    st.plotly_chart(px.bar(counts, x=col, y="count", template="plotly_white"))

if text_cols:
    st.header("Text columns")
    col = st.selectbox("Column", text_cols, key="text")
    all_text = " ".join(df[col].dropna().astype(str))
    if all_text.strip():
        cloud = WordCloud(width=800, height=400, background_color="white").generate(all_text)
        st.image(cloud.to_array())
    else:
        st.info("This column has no text to show.")
