'''
A simple streamlit dashboard
'''
# Loading dependencies
import pandas as pd
import streamlit as st
#import matplotlib.pyplot as plt

# Dataset
#year = [1994, 1999, 2004, 2008, 2015, 2019, 2024, 2026]
year = ['1994', '1999', '2004', '2008', '2015', '2019', '2024', '2026']
price = [1800, 2500,4500,9000,10000,25000,88000,59000]

df = pd.DataFrame({
    'Year': year,
    'Price': price
})

# Page configuration
st.set_page_config(page_title="💬 Dashboard", layout="wide")
st.title("📊 50kg Bag of Rice Price Increase Over 31 Years in Nigeria")

# Sidebar filters
st.sidebar.header("Filters")

# Chart
st.line_chart(df.set_index("Year"))


# Show data table
with st.expander("View Raw Data"):
    st.dataframe(df)