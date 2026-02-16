import streamlit as st
import pandas as pd

st.set_page_config(page_title="Water Quality Inspector", page_icon="💧")
st.title("Water Quality Inspector")

df = pd.read_csv("water_data.csv")

# Calculate metrics
avg_ph = df['pH'].mean()
max_turbidity = df['Turbidity'].max()
avg_lead = df['Lead'].mean()

# Display metrics as big cards
col1, col2, col3 = st.columns(3)
col1.metric("Average pH", f"{avg_ph:.2f}")
col2.metric("Max Turbidity", f"{max_turbidity:.2f}")
col3.metric("Average Lead (mg/L)", f"{avg_lead:.2f}")

st.dataframe(df, use_container_width=True)
