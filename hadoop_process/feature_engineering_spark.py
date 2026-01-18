"""
🔹 Feature Engineering for 4 Stores - PySpark Implementation
🔹 Distributed processing on Hadoop cluster
🔹 Adapted from feature_engineering.ipynb
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col, to_date, dayofweek, month, year, lag, avg, when,
    last, sum as spark_sum, countDistinct, desc
)
from pyspark.sql.window import Window
import time

print("=" * 80)
print("🔹 BDA_TSA: 4-Store Feature Engineering with PySpark")
print("=" * 80)

# ============================================
# STEP 1: Initialize Spark Session
# ============================================
print("\n[1/8] ⚡ Initializing Spark Session...")
spark = SparkSession.builder \
    .appName("BDA_TSA_4Stores") \
    .config("spark.driver.memory", "4g") \
    .config("spark.executor.memory", "2g") \
    .config("spark.sql.shuffle.partitions", "8") \
    .getOrCreate()

print(f"✅ Spark Version: {spark.version}")
print(f"✅ Master: {spark.sparkContext.master}")

# ============================================
# STEP 2: Load Data from HDFS
# ============================================
print("\n[2/8] 📥 Loading data from HDFS...")

# Load training data (4 stores)
df_train = spark.read.csv("hdfs://namenode:8020/bda_tsa/raw/train_stores_1_4.csv", 
                          header=True, inferSchema=True)
print(f"✅ Train data: {df_train.count():,} rows")

# Load support files
df_oil = spark.read.csv("hdfs://namenode:8020/bda_tsa/raw/oil.csv", 
                       header=True, inferSchema=True)
df_holidays = spark.read.csv("hdfs://namenode:8020/bda_tsa/raw/holidays_events.csv", 
                             header=True, inferSchema=True)
df_stores = spark.read.csv("hdfs://namenode:8020/bda_tsa/raw/stores.csv", 
                          header=True, inferSchema=True)
df_items = spark.read.csv("hdfs://namenode:8020/bda_tsa/raw/items.csv", 
                         header=True, inferSchema=True)

print(f"✅ Oil prices: {df_oil.count():,} rows")
print(f"✅ Holidays: {df_holidays.count():,} rows")
print(f"✅ Stores: {df_stores.count():,} rows")
print(f"✅ Items: {df_items.count():,} rows")

# ============================================
# STEP 3: Date Feature Engineering
# ============================================
print("\n[3/8] 📅 Creating date features...")

df_train = df_train.withColumn("date", to_date(col("date")))
df_train = df_train.withColumn("day_of_week", dayofweek(col("date")))
df_train = df_train.withColumn("month", month(col("date")))
df_train = df_train.withColumn("year", year(col("date")))
df_train = df_train.withColumn("is_weekend", 
                               when(col("day_of_week").isin([1, 7]), 1).otherwise(0))

print("✅ Date features created: day_of_week, month, year, is_weekend")

# ============================================
# STEP 4: Oil Price Processing
# ============================================
print("\n[4/8] 🛢️  Processing oil prices...")

df_oil = df_oil.withColumn("date", to_date(col("date")))

# Forward fill missing oil prices
window_fill = Window.orderBy("date").rowsBetween(Window.unboundedPreceding, 0)
df_oil = df_oil.withColumn("dcoilwtico", 
                           last("dcoilwtico", ignorenulls=True).over(window_fill))

df_oil = df_oil.withColumnRenamed("dcoilwtico", "oil_price")

print("✅ Oil prices processed with forward-fill imputation")

# ============================================
# STEP 5: Holiday Processing
# ============================================
print("\n[5/8] 🎉 Processing holidays...")

df_holidays = df_holidays.withColumn("date", to_date(col("date")))
df_holidays_distinct = df_holidays.select("date").distinct() \
    .withColumn("is_holiday", when(col("date").isNotNull(), 1).otherwise(0))

print("✅ Holidays processed")

# ============================================
# STEP 6: Join All Data Sources
# ============================================
print("\n[6/8] 🔗 Joining data sources...")

df_merged = df_train \
    .join(df_stores, on="store_nbr", how="left") \
    .join(df_oil, on="date", how="left") \
    .join(df_holidays_distinct, on="date", how="left") \
    .join(df_items, on="item_nbr", how="left")

# Fill nulls
df_merged = df_merged.fillna({"is_holiday": 0, "oil_price": 0})

print(f"✅ Merged dataset: {df_merged.count():,} rows")

# ============================================
# STEP 7: Lag Features (Window Functions)
# ============================================
print("\n[7/8] 🔄 Creating lag features (this may take a few minutes)...")

# Partition by store and item, order by date
window_spec = Window.partitionBy("store_nbr", "item_nbr").orderBy("date")

# Create lag features
df_lagged = df_merged \
    .withColumn("lag_7", lag("unit_sales", 7).over(window_spec)) \
    .withColumn("lag_14", lag("unit_sales", 14).over(window_spec)) \
    .withColumn("lag_28", lag("unit_sales", 28).over(window_spec))

# Rolling mean (7-day window)
rolling_window = window_spec.rowsBetween(-6, 0)
df_lagged = df_lagged.withColumn("rolling_mean_7", 
                                 avg("unit_sales").over(rolling_window))

# Drop rows with null lags
df_final = df_lagged.na.drop(subset=["lag_7", "lag_14", "lag_28"])

print(f"✅ Lag features created")
print(f"✅ Final dataset: {df_final.count():,} rows")

# ============================================
# STEP 8: Save to HDFS (Parquet Format)
# ============================================
print("\n[8/8] 💾 Saving processed features to HDFS...")

output_path = "hdfs://namenode:8020/bda_tsa/processed/features_4stores.parquet"
df_final.write.mode("overwrite").partitionBy("store_nbr").parquet(output_path)

print(f"✅ Saved to: {output_path}")

# ============================================
# STEP 9: Generate Summary Metrics
# ============================================
print("\n[BONUS] 📊 Generating summary metrics...")

summary = df_final.groupBy("store_nbr").agg(
    countDistinct("item_nbr").alias("unique_items"),
    spark_sum("unit_sales").alias("total_sales"),
    avg("unit_sales").alias("avg_sales")
).orderBy("store_nbr")

summary.show()

# Save summary
summary_path = "hdfs://namenode:8020/bda_tsa/processed/summary_metrics.csv"
summary.coalesce(1).write.mode("overwrite").csv(summary_path, header=True)
print(f"✅ Summary saved to: {summary_path}")

# ============================================
# COMPLETION
# ============================================
print("\n" + "=" * 80)
print("✅ SPARK PROCESSING COMPLETE!")
print("=" * 80)
print(f"📊 Processed {df_final.count():,} rows across 4 stores")
print(f"📁 Output: {output_path}")
print(f"🎯 Ready for model training or dashboard integration")
print("=" * 80)

spark.stop()
