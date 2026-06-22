# import statement
import pandas as pd
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Data Visualization App",
    layout="wide"
)
#Loading the dataset
st.title("Uploading the data file and displaying the first few rows")
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
try:
    df = pd.read_csv(uploaded_file)
except Exception as e:
    st.error(f"Error loading file: {e}")

# Preproessing of the data 
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Dataframe loaded successfully!")
    st.dataframe(df.head())
    st.write("Summary statistics of the dataset:")
    st.write(df.describe())
    st.write("Missing values in the dataset:")
    st.write(df.isnull().sum())
    st.write("Data types of the columns:")
    st.write(df.dtypes)
    numeric_cols = df.select_dtypes(include=np.number).columns
column = st.selectbox(
    "Select Column for Histogram",
    numeric_cols
)
#analysing and charts 
st.write("Data Visualization")
if uploaded_file is not None:
    st.write("Select the type of plot you want to create:")
    plot_type = st.selectbox("Plot Type", ["Scatter Plot", "Line Plot", "Bar Plot", "Histogram", "Box Plot"])
    
    if plot_type == "Scatter Plot":
        x_axis = st.selectbox("Select X-axis", df.columns)
        y_axis = st.selectbox("Select Y-axis", df.columns)
        sns.scatterplot(data=df, x=x_axis, y=y_axis)
        plt.title(f"Scatter Plot of {y_axis} vs {x_axis}")
        st.pyplot(plt)
    
    elif plot_type == "Line Plot":
        x_axis = st.selectbox("Select X-axis", df.columns)
        y_axis = st.selectbox("Select Y-axis", df.columns)
        sns.lineplot(data=df, x=x_axis, y=y_axis)
        plt.title(f"Line Plot of {y_axis} vs {x_axis}")
        st.pyplot(plt)
    
    elif plot_type == "Bar Plot":
        x_axis = st.selectbox("Select X-axis", df.columns)
        y_axis = st.selectbox("Select Y-axis", df.columns)
        sns.barplot(data=df, x=x_axis, y=y_axis)
        plt.title(f"Bar Plot of {y_axis} vs {x_axis}")
        st.pyplot(plt)
    
    elif plot_type == "Histogram":
        column = st.selectbox("Select Column for Histogram", df.columns)
        sns.histplot(data=df, x=column, kde=True)
        plt.title(f"Histogram of {column}")
        st.pyplot(plt)
    
    elif plot_type == "Box Plot":
        x_axis = st.selectbox("Select X-axis (categorical)", df.columns)
        y_axis = st.selectbox("Select Y-axis (numerical)", df.columns)
        sns.boxplot(data=df, x=x_axis, y=y_axis)
        plt.title(f"Box Plot of {y_axis} by {x_axis}")
        st.pyplot(plt)