# Electricity Consumption Prediction System

## Project Synopsis

### Project Title
**Electricity Consumption Prediction Using Machine Learning and Streamlit**

## 1. Introduction
Electricity consumption varies with environmental conditions and usage patterns throughout the day and week. Estimating consumption can help demonstrate how data analysis and machine learning may be applied to energy usage.

The Electricity Consumption Prediction System is a Python-based machine learning application that estimates electricity consumption in kilowatt-hours (kWh). It uses a Random Forest Regressor and provides an interactive dashboard built with Streamlit.

The project uses temperature, humidity, hour, day of week, and weekend status as input features. The included dataset is generated synthetically for educational purposes.

## 2. Objectives
- Demonstrate electricity consumption prediction using supervised machine learning.
- Explore consumption patterns by hour and day.
- Provide an interactive interface for entering prediction inputs.
- Visualize and filter the sample dataset.
- Demonstrate a complete workflow from data generation to model deployment.

## 3. Problem Statement
Understanding how electricity usage changes under different conditions is useful for energy analysis. This project demonstrates a model that estimates consumption from selected weather and time-related inputs. The estimate is illustrative and is not a substitute for a validated utility forecasting system.

## 4. Scope
- Generate an hourly sample dataset.
- Train a Random Forest regression model.
- Display consumption charts and summary statistics.
- Predict consumption from user-provided conditions.
- Preview, filter, and download dataset records.
- Display model evaluation metrics.

## 5. Technology Used
| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas, NumPy | Data handling and numerical operations |
| Scikit-learn | Machine learning and preprocessing |
| RandomForestRegressor | Regression algorithm |
| StandardScaler | Feature scaling in the pipeline |
| Joblib | Save and load trained model |
| Streamlit | Interactive web application |
| Plotly | Interactive charts |

## 6. Software Requirements
- Windows 10/11, Linux, or macOS
- Python 3.10 or higher
- VS Code / PyCharm / another Python editor
- Web browser

## 7. Project Structure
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

## 8. Module Description
- **generate_dataset.py:** Generates hourly sample records and saves `data/electricity_data.csv`.
- **train_model.py:** Loads data, trains a Scikit-learn pipeline, evaluates it, and saves `model/electricity_model.pkl`.
- **app.py:** Provides Home, Analysis, Prediction, Dataset, and About pages.
- **chart.py:** Contains reusable consumption distribution and hourly trend charts.
- **style.py:** Applies custom CSS to the Streamlit application.
- **requirements.txt:** Lists project dependencies.

## 9. Dataset Features
| Field | Description |
|---|---|
| `temperature` | Ambient temperature in °C |
| `humidity` | Relative humidity (%) |
| `hour` | Hour of day, 0–23 |
| `day_of_week` | Monday = 0 through Sunday = 6 |
| `is_weekend` | 1 for weekend, otherwise 0 |
| `consumption_kwh` | Target electricity consumption in kWh |

## 10. System Workflow
```text
Generate sample dataset
        |
        v
Prepare input features and target
        |
        v
Split training and testing data
        |
        v
Train Random Forest regression pipeline
        |
        v
Evaluate and save trained model
        |
        v
Launch Streamlit application
        |
        v
Enter weather and time details
        |
        v
Display estimated consumption
```

## 11. Working of the Project
1. Run `generate_dataset.py` to create the sample CSV file.
2. Run `train_model.py` to train and evaluate the model.
3. The trained pipeline is saved in the `model` folder.
4. Run `streamlit run app.py` to open the dashboard.
5. Explore the Analysis and Dataset pages.
6. On the Prediction page, enter temperature, humidity, hour, and day.
7. View the estimated electricity consumption in kWh.

## 12. Input and Output
**Inputs:** Temperature, humidity, hour of day, and day of week. Weekend status is derived from the selected day.

**Output:** Estimated electricity consumption in kWh.

## 13. Advantages
- Simple and interactive dashboard.
- Demonstrates a complete machine learning workflow.
- Provides visual analysis of hourly and weekly consumption patterns.
- Includes dataset filtering and download.
- Reports MAE, RMSE, and R² evaluation metrics.
- Separates data generation, training, charts, styling, and application code.

## 14. Limitations
- The included dataset is synthetic and may not represent real electricity usage.
- Model performance depends on data quality and representativeness.
- The model uses a limited set of input features.
- The system is a learning demonstration, not a utility-grade forecasting tool.

## 15. Future Enhancements
- Train with verified smart-meter or utility consumption data.
- Add historical consumption and lag features.
- Include holidays, occupancy, and building characteristics.
- Compare additional regression and time-series algorithms.
- Add forecast ranges and model explainability.
- Deploy the application online.

## 16. Testing
| Test | Expected result |
|---|---|
| Run `python generate_dataset.py` | CSV dataset is generated |
| Run `python train_model.py` | Model is trained, metrics displayed, model file saved |
| Run `streamlit run app.py` | Dashboard opens in browser |
| Submit valid prediction inputs | Estimated kWh value is displayed |
| Filter dataset by temperature | Matching records are displayed |

## 17. Conclusion
The Electricity Consumption Prediction System demonstrates how Python and machine learning can estimate electricity usage from weather and time-related inputs. It combines data generation, Random Forest regression, model evaluation, interactive charts, and a Streamlit interface. Since the provided dataset is synthetic, the project is intended for educational demonstration.

## Developed By
**Rakesh Gurjar**  
**Project:** Electricity Consumption Prediction Using Machine Learning and Streamlit  
**Year:** 2026
