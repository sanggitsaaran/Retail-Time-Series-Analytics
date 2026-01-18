#!/bin/bash
# ============================================
# Upload Data to HDFS
# ============================================

echo "============================================"
echo "🔹 Uploading Data to HDFS"
echo "============================================"

WSL_DATA=~/CB.SC.U4AIE23247/bda_tsa_hadoop/data

# Step 1: Create HDFS directories
echo "[1/4] 📁 Creating HDFS directories..."
docker exec -it namenode hdfs dfs -mkdir -p /bda_tsa/raw
docker exec -it namenode hdfs dfs -mkdir -p /bda_tsa/processed
echo "✅ HDFS directories created"

# Step 1.5: Fix permissions for jovyan user
echo ""
echo "[1.5/4] 🔓 Fixing HDFS permissions..."
docker exec -it namenode hdfs dfs -chmod -R 777 /bda_tsa
echo "✅ Permissions set to 777 (allow all users)"

# Step 2: Copy data to namenode container
echo ""
echo "[2/4] 📤 Copying data to namenode container..."
docker cp "$WSL_DATA/train_stores_1_4.csv" namenode:/tmp/
docker cp "$WSL_DATA/oil.csv" namenode:/tmp/
docker cp "$WSL_DATA/holidays_events.csv" namenode:/tmp/
docker cp "$WSL_DATA/stores.csv" namenode:/tmp/
docker cp "$WSL_DATA/items.csv" namenode:/tmp/
echo "✅ Files copied to container"

# Step 3: Upload to HDFS
echo ""
echo "[3/4] ⬆️  Uploading to HDFS..."
docker exec -it namenode hdfs dfs -put /tmp/train_stores_1_4.csv /bda_tsa/raw/
docker exec -it namenode hdfs dfs -put /tmp/oil.csv /bda_tsa/raw/
docker exec -it namenode hdfs dfs -put /tmp/holidays_events.csv /bda_tsa/raw/
docker exec -it namenode hdfs dfs -put /tmp/stores.csv /bda_tsa/raw/
docker exec -it namenode hdfs dfs -put /tmp/items.csv /bda_tsa/raw/
echo "✅ Files uploaded to HDFS"

# Verify
echo ""
echo "[4/4] 📊 Verifying HDFS upload..."
docker exec -it namenode hdfs dfs -ls /bda_tsa/raw/
echo ""
docker exec -it namenode hdfs dfs -ls -d /bda_tsa/processed/
echo "   Permissions:"
docker exec -it namenode hdfs dfs -ls /bda_tsa/

echo ""
echo "============================================"
echo "✅ HDFS Upload Complete"
echo "🎯 Ready for Spark processing"
echo "   Next: bash run_spark_pipeline.sh"
echo "============================================"
