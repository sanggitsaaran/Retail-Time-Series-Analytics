# Big Data Analysis & Time Series Forecasting
## Corporación Favorita Grocery Sales Forecasting

This project demonstrates a complete pipeline for **Big Data Analysis (BDA)** and **Time Series Analysis (TSA)**, moving from raw data ingestion to advanced forecasting and dynamic elasticity analysis.

### 📂 Project Structure

The project is divided into three main stages, represented by three Jupyter Notebooks:

1.  **`data_analysis.ipynb` (EDA)**
    *   **Objective:** Understand the dataset, analyze distributions, and identify key relationships.
    *   **Key Techniques:** Spark SQL for aggregation, Lorenz Curve for Data Skew analysis, Pearson/Spearman Correlation (Oil vs. Sales).

2.  **`feature_engineering.ipynb` (Data Preparation)**
    *   **Objective:** Transform raw data into features suitable for machine learning and statistical modeling.
    *   **Key Techniques:** 
        *   **Spark Window Functions:** Efficiently calculating Lags (7, 14, 28) and Rolling Means (7-day) on large datasets.
        *   **Imputation:** Forward-fill strategy for Oil Prices.
        *   **Stationarity Checks:** ADF Tests and ACF/PACF plots.
        *   **Persistence:** Saving processed features to Parquet format.

3.  **`forecasting_models.ipynb` (Modeling & Evaluation)**
    *   **Objective:** Train and evaluate multiple forecasting models.
    *   **Models Implemented:**
        *   **Spark GBTRegressor:** A Gradient Boosted Tree model (Big Data approach) using engineered features and Item Clustering (K-Means).
        *   **SARIMAX:** Statistical Time Series model incorporating Seasonality and Exogenous variables (Oil, Holidays).
        *   **LSTM (Keras):** Deep Learning model for sequence prediction.
    *   **Novelty:** **Time-Varying Contextual Elasticity** using Rolling OLS to analyze how the sensitivity of sales to oil prices changes over time (with Confidence Intervals).

### 🛠️ Technologies & Libraries

*   **Big Data:** Apache Spark (PySpark)
*   **Time Series:** Statsmodels (SARIMAX, RollingOLS, ADF)
*   **Deep Learning:** TensorFlow / Keras (LSTM)
*   **Machine Learning:** Scikit-Learn (Metrics, Preprocessing)
*   **Data Manipulation:** Pandas, Numpy
*   **Visualization:** Matplotlib

### 🚀 Getting Started

1.  **Prerequisites:**
    Ensure you have Python 3.8+ and the required libraries installed.
    ```bash
    pip install -r requirements.txt
    ```
    *Note: For Windows, ensure you have the necessary Hadoop binaries (winutils.exe) or use the provided `socketserver` patch in the notebooks.*

2.  **Execution Order:**
    Run the notebooks in the following order to ensure data dependencies are met:
    1.  `data_analysis.ipynb`
    2.  `feature_engineering.ipynb`
    3.  `forecasting_models.ipynb`

### 📊 Key Results

*   **Data Skew:** Identified that a small fraction of items drive the majority of sales, justifying the focus on high-volume items/stores for the pilot.
*   **Model Comparison:** Evaluated GBT, SARIMAX, and LSTM using RMSE, MAE, and SMAPE.
*   **Dynamic Elasticity:** Discovered that the correlation between Oil Prices and Sales is not static, but fluctuates significantly, providing deeper economic context.

---
*Academic Project - Semester 6*
