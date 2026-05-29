import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Sales Dashboard")

df = pd.read_csv("samplesuperstore.csv")

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Total Sales")
st.write(df["Sales"].sum())

sales_by_category = df.groupby("Category")["Sales"].sum()

fig, ax = plt.subplots()
sales_by_category.plot(kind="bar", ax=ax)

st.pyplot(fig)