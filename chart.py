import plotly.express as px
import streamlit as st

def show_consumption_distribution(data):
    fig = px.histogram(
        data, x="consumption_kwh", nbins=30,
        title="Electricity Consumption Distribution",
        labels={"consumption_kwh": "Consumption (kWh)"}
    )
    st.plotly_chart(fig, use_container_width=True)

def show_hourly_consumption(data):
    hourly = data.groupby("hour", as_index=False)["consumption_kwh"].mean()
    fig = px.line(
        hourly, x="hour", y="consumption_kwh", markers=True,
        title="Average Consumption by Hour",
        labels={"hour": "Hour of Day", "consumption_kwh": "Average Consumption (kWh)"}
    )
    st.plotly_chart(fig, use_container_width=True)
