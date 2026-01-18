#!/bin/bash
# ============================================
# Download Results from HDFS
# ============================================

echo "============================================"
echo "🔹 Downloading Results from HDFS"
echo "============================================"

OUTPUT_DIR=~/CB.SC.U4AIE23247/bda_tsa_hadoop/output

# Step 1: Download processed features
echo "[1/3] 📥 Downloading processed features..."
docker exec -it namenode hdfs dfs -get \
    /bda_tsa/processed/features_4stores.parquet \
    /tmp/features_4stores.parquet

docker cp namenode:/tmp/features_4stores.parquet "$OUTPUT_DIR/"
echo "✅ Features downloaded to: $OUTPUT_DIR/features_4stores.parquet"

# Step 2: Download summary metrics
echo ""
echo "[2/3] 📥 Downloading summary metrics..."
docker exec -it namenode hdfs dfs -get \
    /bda_tsa/processed/summary_metrics.csv \
    /tmp/summary_metrics.csv

docker cp namenode:/tmp/summary_metrics.csv "$OUTPUT_DIR/"
echo "✅ Summary downloaded to: $OUTPUT_DIR/summary_metrics.csv"

# Step 3: Copy to Windows (optional)
echo ""
echo "[3/3] 📂 Copying to Windows backup location..."
WIN_BACKUP="/mnt/d/Academics (D)/SEM-6/PROJECTS/BDA_TSA/hadoop_output"
mkdir -p "$WIN_BACKUP"
cp -r "$OUTPUT_DIR"/* "$WIN_BACKUP/"
echo "✅ Backup created at: D:\Academics (D)\SEM-6\PROJECTS\BDA_TSA\hadoop_output"

# Display summary
echo ""
echo "============================================"
echo "✅ DOWNLOAD COMPLETE"
echo "============================================"
echo "📁 WSL Location:"
echo "   $OUTPUT_DIR"
echo ""
echo "📁 Windows Location:"
echo "   D:\Academics (D)\SEM-6\PROJECTS\BDA_TSA\hadoop_output"
echo ""
echo "📊 Files:"
ls -lh "$OUTPUT_DIR"
echo "============================================"
