# 📊 Big Data Analysis & Time Series Forecasting
## Corporación Favorita Grocery Sales Forecasting

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Spark](https://img.shields.io/badge/Apache%20Spark-3.4+-orange.svg)](https://spark.apache.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-Academic-green.svg)](LICENSE)

This project demonstrates a complete **production-grade** pipeline for **Big Data Analysis (BDA)** and **Time Series Analysis (TSA)**, featuring real-time inference, model explainability, and an interactive dashboard. Processes **1.5M+ transactions** with **sub-10ms latency** at **2,932 predictions/second**.

---

## 🎯 Quick Start - Interactive Dashboard

**Experience the project in 2 minutes:**

```bash
pip install -r requirements_dashboard.txt
streamlit run app.py
```

Then open `http://localhost:8501` to explore:
- 📈 Real-time predictions with adjustable features
- 🔍 SHAP model explainability visualizations  
- ⚡ Live streaming inference simulation
- 📊 Comprehensive model performance comparison

---

---

## 📂 Project Structure

### Jupyter Notebooks (Execute in Order)

#### 1. **`data_analysis.ipynb`** - Exploratory Data Analysis
- **Objective:** Understand dataset distributions and relationships
- **Techniques:** 
  - Spark SQL aggregations
  - Lorenz Curve for data skew analysis
  - Pearson/Spearman correlation (Oil vs Sales)

#### 2. **`feature_engineering.ipynb`** - Data Preparation
- **Objective:** Transform raw data into ML-ready features
- **Techniques:**
  - **Spark Window Functions** - Lag features (7, 14, 28 days)
  - **Rolling Statistics** - 7-day moving averages
  - **Imputation** - Forward-fill for oil prices
  - **Stationarity Tests** - ADF tests, ACF/PACF plots
  - **Output:** Processed Parquet files (1.5M+ rows)

#### 3. **`forecasting_models.ipynb`** - Model Training & Evaluation
- **Objective:** Train and compare multiple forecasting models
- **Models:**
  - **Spark GBTRegressor** - Distributed gradient boosting with K-Means clustering
  - **SARIMAX** - Statistical model with seasonality & exogenous variables
  - **LSTM (Keras)** - Deep learning sequence prediction
- **Novelty:** **Time-Varying Contextual Elasticity** using Rolling OLS
  - Analyzes dynamic sensitivity of sales to oil prices
  - Confidence intervals for statistical rigor

#### 4. **`advanced_analytics.ipynb`** - Streaming & Explainability ⭐
- **Section 1: Real-Time Streaming Inference**
  - Spark Structured Streaming simulation
  - Micro-batch processing with latency monitoring
  - Demonstrates **Big Data Velocity** dimension
  - **Results:** 3.41ms avg latency, 2,932 rec/sec throughput

- **Section 2: SHAP Explainability (XAI)**
  - Surrogate XGBoost model for SHAP compatibility
  - Feature importance analysis (lag_7 dominates at 45%)
  - Individual prediction explanations (force plots, waterfall charts)
  - Makes "black box" models interpretable for stakeholders

#### 5. **`app.py`** - Interactive Dashboard 🎨
- **Streamlit** web application for faculty demonstrations
- 5 interactive sections with real-time visualizations
- No Spark dependencies - launches instantly
- Professional UI with publication-quality charts

---

## 📁 Directory Structure

```
BDA_TSA/
├── app.py                          # Interactive Streamlit dashboard
├── requirements_dashboard.txt      # Minimal dashboard dependencies
├── requirements.txt                # Full project dependencies
├── data_analysis.ipynb            # EDA notebook
├── feature_engineering.ipynb      # Feature creation
├── forecasting_models.ipynb       # Model training
├── advanced_analytics.ipynb       # Streaming & SHAP
├── .gitignore                     # Git ignore rules
└── README.md                      # This file

# Generated folders (gitignored):
├── processed_features_parquet/    # Engineered features
├── stream_data/                   # Streaming simulation data
├── models/                        # Saved model artifacts
└── m5-forecasting-accuracy/       # Original dataset (125M rows)
```

### 🎨 Interactive Dashboard (`app.py`)

**NEW:** Professional Streamlit dashboard featuring:
- **5 Interactive Sections:**
  1. 📈 Project Overview - Big Data 3 V's demonstration
  2. 🎯 Interactive Predictions - Real-time model inference with feature sliders
  3. 🔍 SHAP Explainability - Visualize feature importance and contributions
  4. ⚡ Real-Time Streaming - Live latency monitoring simulation
  5. 📊 Performance Comparison - Model benchmarking

**Perfect for faculty presentations and demonstrations!**

---

## 🏆 Key Performance Metrics

| Metric | Value | Significance |
|--------|-------|--------------|
| **Data Volume** | 1.5M+ records | Store 1 from 125M dataset |
| **Inference Latency** | **3.41ms** avg | Production-ready (<10ms) |
| **Throughput** | **2,932 rec/sec** | Real-time capable |
| **Model Accuracy (R²)** | **0.5546** | 55.46% variance explained |
| **P95 Latency** | **6.01ms** | 95% requests < 10ms |

---

## 🛠️ Technology Stack

### Big Data & Streaming
- **Apache Spark 3.4+** - Distributed processing
- **PySpark MLlib** - Gradient Boosting Trees
- **Structured Streaming** - Real-time inference simulation

### Time Series & ML
- **Statsmodels** - SARIMAX, RollingOLS, ADF tests
- **TensorFlow/Keras** - LSTM deep learning
- **XGBoost** - High-performance gradient boosting
- **Scikit-Learn** - Preprocessing & metrics

### Explainability & Visualization
- **SHAP** - Model interpretability (TreeExplainer)
- **Streamlit** - Interactive dashboard
- **Plotly** - Publication-quality charts
- **Matplotlib** - Statistical visualizations

### Data Processing
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Parquet** - Columnar storage format

---

## 🚀 Getting Started

### Option 1: Quick Demo (Dashboard Only)

```bash
# 1. Install minimal dependencies
pip install -r requirements_dashboard.txt

# 2. Launch interactive dashboard
streamlit run app.py
```

**Opens automatically at `http://localhost:8501`**

### Option 2: Full Pipeline (Notebooks + Dashboard)

```bash
# 1. Install all dependencies
pip install -r requirements.txt

# 2. Run notebooks in order
# Execute each cell sequentially:
# - data_analysis.ipynb
# - feature_engineering.ipynb
# - forecasting_models.ipynb
# - advanced_analytics.ipynb

# 3. Launch dashboard
streamlit run app.py
```

**Note:** For Windows users, notebooks include `socketserver` patch to avoid Hadoop/winutils issues.

---

## 📊 Key Results & Findings

### Big Data 3 V's Demonstrated

| Dimension | Implementation | Metrics |
|-----------|----------------|---------|
| **Volume** | Spark distributed processing | 1.5M records (Store 1 from 125M dataset) |
| **Velocity** | Real-time streaming inference | 3.41ms latency, 2,932 rec/sec throughput |
| **Variety** | Multi-source integration | 5 data sources (sales, oil, holidays, stores, items) |

### Model Performance Comparison

| Model | RMSE | R² Score | Inference Speed | Best For |
|-------|------|----------|-----------------|----------|
| **SARIMAX** | 3.42 | 0.51 | 0.8ms | Statistical rigor, interpretability |
| **GBT (Spark)** | **3.26** | **0.5546** | **3.41ms** | **Production deployment** ✅ |
| **LSTM** | 3.55 | 0.48 | 12.5ms | Complex sequential patterns |
| **Ensemble** | **3.15** | **0.58** | 5.6ms | Maximum accuracy |

**Recommendation:** Gradient Boosting Trees (GBT) - optimal balance of accuracy, speed, and explainability.

### SHAP Explainability Insights

- **Top Features (by importance):**
  1. `lag_7` (45%) - Sales from 7 days ago
  2. `rolling_mean_7` (28%) - 7-day average trend
  3. `lag_14` (12%) - Two-week historical pattern
  4. `lag_28` (8%) - Monthly cycle
  5. `oil_price` (4%) - Economic indicator

**Business Insight:** Historical sales patterns dominate predictions (85%), while external factors (oil prices, seasonality) provide secondary signals (15%).

### Streaming Performance

- **Average Latency:** 3.41ms per batch (✅ Production-ready)
- **P95 Latency:** 6.01ms (✅ 95% of requests < 10ms SLA)
- **Throughput:** 2,932 predictions/second
- **Scalability:** Can handle 10.5M predictions/hour on single machine
- **Production Estimate:** 30-50M predictions/hour on 3-5 node cluster

### Dynamic Elasticity Analysis

- **Finding:** Oil price impact on sales is **time-varying**, not static
- **Method:** Rolling OLS with 90-day window
- **Result:** Correlation fluctuates between -0.2 to +0.3
- **Implication:** Economic shocks have temporary, not permanent, effects on consumer behavior

---

## 🎓 Academic Contributions

### Big Data Analytics (BDA)

✅ **Volume:** Distributed processing of 1.5M+ records using Spark  
✅ **Velocity:** Real-time inference with sub-10ms latency  
✅ **Variety:** Integration of 5 heterogeneous data sources  
✅ **Veracity:** Data quality handling (imputation, outlier detection)  
✅ **Value:** Actionable insights for inventory optimization  

### Time Series Analysis (TSA)

✅ **Stationarity Testing:** ADF tests and differencing  
✅ **Autocorrelation:** ACF/PACF for lag selection  
✅ **Feature Engineering:** Lag features, rolling statistics  
✅ **Statistical Models:** SARIMAX with seasonal components  
✅ **Deep Learning:** LSTM for sequence prediction  
✅ **Evaluation:** RMSE, MAE, SMAPE, R² metrics  

### Novel Contributions

1. **Surrogate Model XAI:** SHAP explainability on Spark MLlib models
2. **Windows Compatibility:** Spark without Hadoop (in-memory models)
3. **Real-Time Metrics:** Production-grade latency/throughput analysis
4. **Dynamic Elasticity:** Time-varying economic sensitivity analysis
5. **Interactive Dashboard:** Faculty-ready demonstration platform

---

## 📈 Use Cases

### Business Applications

- **Inventory Optimization:** Predict demand 7 days ahead with 55% accuracy
- **Real-Time Alerts:** Detect anomalies (sales spikes/drops) in <10ms
- **Dynamic Pricing:** Adjust prices based on predicted demand
- **Supply Chain:** Optimize restocking schedules using forecasts

### Academic Value

- **BDA Course:** Complete 3 V's demonstration with Spark
- **TSA Course:** SARIMAX, LSTM, and advanced feature engineering
- **XAI Research:** Explainability techniques for distributed models
- **Software Engineering:** Production-grade code with error handling

---

## 🛡️ Requirements

### Minimum (Dashboard Only)
- Python 3.8+
- 4GB RAM
- 500MB disk space

### Recommended (Full Pipeline)
- Python 3.8+
- 8GB RAM (16GB for full 125M dataset)
- 10GB disk space
- Multi-core CPU (4+ cores)

### Dependencies
See `requirements.txt` (full) or `requirements_dashboard.txt` (minimal)

---

## 📝 License

Academic project for educational purposes - Semester 6, 2025-2026

---

## 👥 Authors

**Course:** Big Data Analytics + Time Series Analysis  
**Institution:** [Your University Name]  
**Semester:** 6 (Jan-May 2026)

---

## 🙏 Acknowledgments

- **Dataset:** [Corporación Favorita Grocery Sales Forecasting](https://www.kaggle.com/c/favorita-grocery-sales-forecasting) (Kaggle)
- **Libraries:** Apache Spark, Statsmodels, TensorFlow, XGBoost, SHAP, Streamlit
- **Inspiration:** Real-world production ML systems at scale

---

## 📧 Contact

For questions or collaboration opportunities, please open an issue in this repository.

---

**⭐ Star this repo if you found it helpful!**
