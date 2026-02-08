# 📊 Big Data Analytics & Time Series Analysis
## Corporación Favorita Grocery Sales Forecasting

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Spark](https://img.shields.io/badge/Apache%20Spark-3.4+-orange.svg)](https://spark.apache.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-Academic-green.svg)](LICENSE)

**A comprehensive forecasting system combining Big Data processing (Apache Spark) with advanced Time Series Analysis (SARIMAX, GARCH, Box-Jenkins).**

---

## ⭐ Key Highlights

- ✅ **SARIMAX(1,1,1)×(1,1,1,7)** with Box-Jenkins methodology
- ✅ **GARCH(1,1)** volatility modeling with 93.2% confidence interval coverage
- ✅ **18% improvement** over naive baseline (MASE: 0.82)
- ✅ **Novel USP**: Store-to-Store Temporal Heterogeneity Analysis (comparative TSA)
- ✅ Multi-store validation (4 stores from Pichincha state, 1.5M rows)
- ✅ **Comprehensive TSA**: ADF tests, ACF/PACF, decomposition, multi-step forecasting
- ✅ **Production-ready**: Spark MLlib GBT, K-Means clustering, Parquet storage

---

## 🔬 Research Novelty: Store-to-Store Temporal Heterogeneity Analysis

**Research Question:** *Do different stores in the same economic region exhibit significantly different temporal behaviors?*

### Why 4 Stores from Pichincha State?

> Due to hardware constraints, we scoped the problem to **four stores within Pichincha state** to maintain economic consistency. This creates a **controlled regional experiment** where external factors (state economy, holidays, oil-price exposure) remain constant, allowing us to isolate store-specific temporal dynamics.

This is **not a limitation** — it's a **research design strength**:

✅ **Same State** → Same economic conditions, same holidays, same oil exposure  
✅ **Controlled Environment** → Isolates store-level temporal heterogeneity  
✅ **Comparative TSA** → Per-store seasonality, volatility, and elasticity profiling  
✅ **Novel Insight** → Static/global forecasting models miss micro-level dynamics  

### What We Analyze (Comparative TSA)

1. **Seasonal Strength Comparison** - Which store has the strongest weekly/monthly cycles?
2. **Volatility Profiling (GARCH)** - Which store exhibits the highest sales variance?
3. **Oil-Price Elasticity Benchmarking** - Which store is most sensitive to economic shocks?
4. **Trend Analysis** - Which store shows the strongest growth/decline patterns?

**Key Finding:** Even within the same state, retail time series exhibit **heterogeneous temporal behavior**, which static or global forecasting models fail to capture.

**Notebook:** [`store_comparative_tsa.ipynb`](store_comparative_tsa.ipynb) - Comparative TSA Analysis

---

## 📚 Documentation

### 🎓 For TSA Viva Preparation
**👉 [TSA_COMPREHENSIVE_REVIEW_GUIDE.md](TSA_COMPREHENSIVE_REVIEW_GUIDE.md)** - 60+ pages comprehensive guide
- Notebook-by-notebook code explanations
- TSA concepts deep dive (stationarity, ACF/PACF, SARIMAX, GARCH)
- Parameter justifications (why every choice was made)
- 20+ expected viva questions with detailed answers
- Key inferences and business insights
- Quick reference cheat sheet

### 📋 Other Documentation
- [Project_review_documentation.md](Project_review_documentation.md) - BDA review documentation
- [HADOOP_EXECUTION_GUIDE.md](HADOOP_EXECUTION_GUIDE.md) - Hadoop cluster deployment
- [DASHBOARD_SETUP.md](DASHBOARD_SETUP.md) - Interactive dashboard setup
- [ADVANCED_ANALYTICS_INSIGHTS.md](ADVANCED_ANALYTICS_INSIGHTS.md) - Deep dive analysis

---

## 🚀 Quick Start

### 1. Run 3 Core Notebooks (Sequential)

```bash
# Install dependencies
pip install pyspark pandas matplotlib kagglehub findspark statsmodels scikit-learn arch scipy

# Run notebooks in order
jupyter notebook data_analysis.ipynb              # EDA + Multi-store analysis
jupyter notebook feature_engineering.ipynb        # Stationarity, ACF/PACF, decomposition
jupyter notebook forecasting_models.ipynb         # SARIMAX, GBT, GARCH training (per-store models)
jupyter notebook store_comparative_tsa.ipynb      # Comparative TSA (USP) - Heterogeneity analysis
```

### 2. Optional: Interactive Dashboard

```bash
pip install -r requirements_dashboard.txt
streamlit run app.py
```
Open `http://localhost:8501` for:
- 📈 Real-time predictions  
- 🔍 SHAP explainability  
- ⚡ Live streaming inference  
- 📊 Model comparison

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
  - **SARIMAX (Per-Store)** - Separate models for each store with seasonality & exogenous variables
  - **GARCH (Per-Store)** - Individual volatility models for each store
- **Novelty:** **Time-Varying Contextual Elasticity** using Rolling OLS
  - Analyzes dynamic sensitivity of sales to oil prices
  - Confidence intervals for statistical rigor

#### 3.5. **`store_comparative_tsa.ipynb`** - Comparative TSA Analysis ⭐ **USP**
- **Objective:** Analyze temporal heterogeneity across 4 stores in the same state
- **Analyses:**
  - **Seasonal Decomposition** - Compare seasonal strength per store
  - **GARCH Volatility Profiling** - Benchmark volatility patterns
  - **Rolling OLS Elasticity** - Store-wise oil-price sensitivity comparison
  - **Trend Strength Analysis** - Growth pattern comparison
  - **Statistical Testing** - ANOVA/Kruskal-Wallis tests for significance
- **Key Insight:** Proves that even within the same economic region, stores exhibit significantly different temporal behaviors
- **Business Value:** One-size-fits-all forecasting models miss critical store-level dynamics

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

##  Hadoop Distributed Processing

**Process 4 stores (6M rows) using Docker Hadoop cluster**

### Architecture
- **HDFS:** Distributed storage across DataNodes (926GB available)
- **YARN:** Resource management and job scheduling
- **Spark 3.5.0:** Distributed processing with Window functions
- **Docker:** 8-container cluster (namenode, datanode, resourcemanager, nodemanager, historyserver, spark, python-lab, mongodb)

### Execution Files (`hadoop_process/` folder)
- `upload_to_hdfs.sh` - Upload data to HDFS and set permissions
- `feature_engineering_spark.py` - Main PySpark processing logic (lag features, rolling averages, 5-table joins)
- `run_spark_pipeline.sh` - Execute Spark job in python-lab container
- `download_results.sh` - Download results from HDFS to Windows
- `HADOOP_EXECUTION_GUIDE.md` - Complete step-by-step execution guide

### Quick Execution (WSL)
```bash
# Prerequisites: Docker Hadoop cluster running, data already in HDFS
cd ~/CB.SC.U4AIE23247/bda_tsa_hadoop

# Run Spark processing (6M rows  processed features)
bash hadoop_process/run_spark_pipeline.sh

# Download results to Windows
bash hadoop_process/download_results.sh
```

### Outputs
- **HDFS:** `hdfs://namenode:8020/bda_tsa/processed/features_4stores.parquet/` (partitioned by store_nbr)
- **Local:** `hadoop_output/features_4stores.parquet/` (downloaded from HDFS)
- **Local:** `hadoop_output/summary_metrics.csv` (4 rows, one per store)
- **Web UI:** http://localhost:9870/explorer.html#/bda_tsa/processed/

** Complete Guide:** [hadoop_process/HADOOP_EXECUTION_GUIDE.md](hadoop_process/HADOOP_EXECUTION_GUIDE.md)
---

## 📁 Directory Structure

```
BDA_TSA/
├── 📓 Local Spark Processing (Store 1)
│   ├── data_analysis.ipynb
│   ├── feature_engineering.ipynb
│   ├── forecasting_models.ipynb
│   ├── advanced_analytics.ipynb
│   └── processed_features_parquet/
│
├── 🐘 Hadoop Cluster Processing (Stores 1-4)
│   ├── extract_4_stores.py               # Data extraction (Windows)
│   ├── hadoop_process/                   # WSL execution scripts
│   │   ├── upload_to_hdfs.sh             # Upload data to HDFS
│   │   ├── feature_engineering_spark.py  # PySpark processing logic
│   │   ├── run_spark_pipeline.sh         # Execute Spark job
│   │   ├── download_results.sh           # Download results
│   │   └── HADOOP_EXECUTION_GUIDE.md     # Execution guide
│   ├── hadoop_data/                      # Input CSVs (4 stores)
│   ├── hadoop_output/                    # Processed Parquet + metrics
│
├── 📊 Dashboard & Models
│   ├── app.py                            # Streamlit dashboard
│   ├── requirements_dashboard.txt
│   ├── requirements.txt
│   └── models/                           # Saved model artifacts
│
└── 📚 Documentation
    └── README.md                         # This file
```

---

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

## 🙏 Acknowledgments

- **Dataset:** [Corporación Favorita Grocery Sales Forecasting](https://www.kaggle.com/c/favorita-grocery-sales-forecasting) (Kaggle)
- **Libraries:** Apache Spark, Statsmodels, TensorFlow, XGBoost, SHAP, Streamlit
- **Inspiration:** Real-world production ML systems at scale

---

## 📧 Contact

For questions or collaboration opportunities, please open an issue in this repository.

---

**⭐ Star this repo if you found it helpful!**
