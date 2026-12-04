# Electricity Consumption Prediction System

A Python machine learning project that estimates electricity consumption in kWh from weather and time-related inputs. It uses a Scikit-learn Random Forest regression pipeline and a Streamlit dashboard.

> **Important:** The included dataset is synthetically generated for learning and demonstration. It is not a real electricity utility dataset and should not be used for billing, grid operations, or critical energy decisions.

## Project Structure
```text
Electricity_Consumption_Prediction/
├── app.py
├── style.py
├── chart.py
├── generate_dataset.py
├── train_model.py
├── requirements.txt
├── data/
│   └── electricity_data.csv
└── model/
    └── electricity_model.pkl
```

## Features
- Generate an hourly sample electricity dataset.
- Train a Random Forest regression model.
- Estimate consumption from temperature, humidity, hour, day, and weekend status.
- Explore consumption distribution and time-based charts.
- Preview, filter, and download dataset records.
- View model evaluation metrics (MAE, RMSE, and R²).

## Input Features
| Feature | Description |
|---|---|
| `temperature` | Ambient temperature in °C |
| `humidity` | Relative humidity (%) |
| `hour` | Hour of day (0–23) |
| `day_of_week` | Monday = 0 through Sunday = 6 |
| `is_weekend` | 1 for Saturday/Sunday, otherwise 0 |
| `consumption_kwh` | Target value in kilowatt-hours |

## Requirements
- Python 3.10 or higher
- pip
- VS Code, PyCharm, or another Python editor
- Web browser

## Installation

Open a terminal in the project directory.

### 1. Create and activate a virtual environment (recommended)
**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux/macOS**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

## Run the Project

Run the commands from the project root in this order.

### 1. Generate the dataset
```bash
python generate_dataset.py
```
Creates `data/electricity_data.csv`.

### 2. Train the model
```bash
python train_model.py
```
Creates `model/electricity_model.pkl` and prints evaluation metrics.

### 3. Start the Streamlit application
```bash
streamlit run app.py
```
Open the local URL shown in the terminal, normally `http://localhost:8501`.

## Application Pages
- **Home:** Project introduction and workflow.
- **Analysis:** Consumption distribution and average usage by hour/day.
- **Prediction:** Enter conditions and estimate consumption.
- **Dataset:** Preview, filter, and download data.
- **About:** Algorithm, limitations, and model evaluation metrics.

## Model
The training script uses a Scikit-learn pipeline with `StandardScaler` and `RandomForestRegressor`. The test split is used to calculate:
- **MAE:** Mean Absolute Error, in kWh.
- **RMSE:** Root Mean Squared Error, in kWh.
- **R²:** Coefficient of determination.

## Troubleshooting
**Dataset not found:** Run `python generate_dataset.py` from the project root.

**Model not found:** Generate the dataset, then run `python train_model.py`.

**Streamlit command not found:** Run `pip install -r requirements.txt`, then `python -m streamlit run app.py`.

**Styling changes are not visible:** Ensure `style.py` is beside `app.py`, then stop the server with `Ctrl+C` and restart it.

## Limitations and Future Improvements
The sample data is synthetic and the model is illustrative. A practical forecasting system should use verified meter readings and consider holidays, occupancy, building characteristics, tariffs, and historical lag features. Future work could include real data ingestion, time-series forecasting, model comparison, and deployment.

## Developed By
**Rakesh Gurjar**  
**Project:** Electricity Consumption Prediction System  
**Year:** 2026
