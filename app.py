import os
import joblib
import pandas as pd
import plotly.express as px
import streamlit as st
from chart import show_consumption_distribution, show_hourly_consumption
from style import apply_custom_styles

st.set_page_config(page_title="Electricity Consumption Prediction", page_icon="⚡", layout="wide")
apply_custom_styles()

DATA_FILE = "data/electricity_data.csv"
MODEL_FILE = "model/electricity_model.pkl"

@st.cache_data
def load_dataset():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return None

@st.cache_resource
def load_model():
    if os.path.exists(MODEL_FILE):
        return joblib.load(MODEL_FILE)
    return None

data = load_dataset()
model_bundle = load_model()

st.sidebar.title("⚡ Electricity Predictor")
page = st.sidebar.radio("Navigation", ["Home", "Analysis", "Prediction", "Dataset", "About"])
st.divider()
st.sidebar.caption("Electricity Consumption Prediction System")
st.sidebar.caption("Developed By : Rakesh Gurjar")



if page == "Home":
    st.title("Electricity Consumption Prediction")
    st.write("### Smart energy insights using Machine Learning")
    st.info("This educational project uses a generated sample dataset. Predictions are demonstrations, not utility-grade forecasts.")
    c1, c2, c3 = st.columns(3)
    c1.metric("Dataset Records", f"{len(data):,}" if data is not None else "Not generated")
    c2.metric("Prediction Model", "Random Forest")
    c3.metric("Target", "Consumption (kWh)")
    st.subheader("Project Overview")
    st.write("Estimate electricity consumption from temperature, humidity, hour of day, day of week, and weekend status.")
    st.subheader("Workflow")
    st.markdown("1. Generate sample electricity data.\n2. Train the regression model.\n3. Explore usage patterns.\n4. Enter conditions to estimate consumption.")
    st.subheader("Technology Stack")
    st.write("Python • Pandas • Scikit-learn • Random Forest Regressor • Streamlit • Plotly")

elif page == "Analysis":
    st.title("Electricity Consumption Analysis")
    if data is None:
        st.warning("Dataset not found. Run `python generate_dataset.py` first.")
    else:
        a, b, c = st.columns(3)
        a.metric("Average Consumption", f"{data.consumption_kwh.mean():.2f} kWh")
        b.metric("Maximum Consumption", f"{data.consumption_kwh.max():.2f} kWh")
        c.metric("Minimum Consumption", f"{data.consumption_kwh.min():.2f} kWh")
        show_consumption_distribution(data)
        show_hourly_consumption(data)
        daily = data.groupby("day_of_week", as_index=False)["consumption_kwh"].mean()
        daily["day_name"] = daily["day_of_week"].map({
            0:"Monday",1:"Tuesday",2:"Wednesday",3:"Thursday",
            4:"Friday",5:"Saturday",6:"Sunday"
        })
        fig = px.bar(daily, x="day_name", y="consumption_kwh",
                     title="Average Consumption by Day",
                     labels={"day_name":"Day","consumption_kwh":"Average Consumption (kWh)"})
        st.plotly_chart(fig, use_container_width=True)

elif page == "Prediction":
    st.title("Predict Electricity Consumption")
    st.write("Enter the conditions below to estimate electricity usage.")
    if model_bundle is None:
        st.warning("Trained model not found. Run `python train_model.py` first.")
    else:
        with st.form("prediction_form"):
            c1, c2 = st.columns(2)
            temperature = c1.slider("Temperature (°C)", 5.0, 45.0, 28.0, 0.5)
            humidity = c2.slider("Humidity (%)", 15.0, 95.0, 60.0, 1.0)
            hour = c1.slider("Hour of Day", 0, 23, 18)
            day = c2.selectbox("Day of Week", options=list(range(7)),
                               format_func=lambda x: ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"][x])
            weekend = int(day >= 5)
            submitted = st.form_submit_button("Predict Consumption")
        if submitted:
            input_data = pd.DataFrame([{
                "temperature": temperature, "humidity": humidity,
                "hour": hour, "day_of_week": day, "is_weekend": weekend
            }])
            prediction = model_bundle["pipeline"].predict(input_data)[0]
            st.success(f"Estimated Electricity Consumption: {prediction:.2f} kWh")
            st.caption("This is a model estimate based on the sample training data.")

elif page == "Dataset":
    st.title("Electricity Dataset")
    if data is None:
        st.warning("Dataset not found. Run `python generate_dataset.py` first.")
    else:
        st.write("### Dataset Preview")
        st.dataframe(data.head(100), use_container_width=True)
        st.write("### Filter Records")
        max_temp = float(data.temperature.max())
        min_temp = float(data.temperature.min())
        selected = st.slider("Temperature range (°C)", min_temp, max_temp, (min_temp, max_temp))
        filtered = data[data.temperature.between(selected[0], selected[1])]
        st.write(f"Showing {len(filtered)} of {len(data)} records")
        st.dataframe(filtered, use_container_width=True)
        st.download_button("Download Filtered CSV", filtered.to_csv(index=False), "filtered_electricity_data.csv", "text/csv")

else:
    st.title("About the Project")
    st.subheader("Electricity Consumption Prediction System")
    st.write("This project demonstrates a supervised machine learning regression workflow.")
    st.write("**Algorithm:** Random Forest Regressor")
    st.write("**Input features:** Temperature, humidity, hour, day of week, weekend indicator.")
    st.write("**Target:** Electricity consumption in kWh.")
    st.write("**Limitations:** The generated dataset is illustrative. Real energy forecasting requires validated meter readings, calendar effects, building information, and appropriate evaluation.")
    if model_bundle is not None:
        st.subheader("Model Evaluation")
        m = model_bundle["metrics"]
        x, y, z = st.columns(3)
        x.metric("MAE", f"{m['mae']:.3f} kWh")
        y.metric("RMSE", f"{m['rmse']:.3f} kWh")
        z.metric("R² Score", f"{m['r2']:.3f}")
