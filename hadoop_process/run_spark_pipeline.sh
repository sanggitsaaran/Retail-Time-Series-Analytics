#!/bin/bash
# ============================================
# Run Spark Pipeline in Docker
# ============================================

echo "============================================"
echo "🔹 Executing Spark Pipeline"
echo "============================================"

SCRIPT_PATH=~/CB.SC.U4AIE23247/bda_tsa_hadoop/scripts/feature_engineering_spark.py

# Step 1: Copy Spark script to python-lab container
echo "[1/3] 📤 Copying Spark script to python-lab container..."
docker cp "$SCRIPT_PATH" python-lab:/home/jovyan/work/feature_engineering_spark.py
echo "✅ Script copied"

# Step 2: Run Spark job
echo ""
echo "[2/3] ⚡ Running Spark job (this will take 5-10 minutes)..."
echo "    (Monitor progress below)"
echo ""

docker exec -it python-lab spark-submit \
    --master local[4] \
    --driver-memory 4g \
    --executor-memory 2g \
    --conf spark.sql.shuffle.partitions=8 \
    /home/jovyan/work/feature_engineering_spark.py

EXIT_CODE=$?

# Step 3: Check result
echo ""
if [ $EXIT_CODE -eq 0 ]; then
    echo "✅ Spark job completed successfully!"
    echo ""
    echo "📊 Verifying HDFS outputs..."
    docker exec -it namenode hdfs dfs -ls /bda_tsa/processed/
else
    echo "❌ Spark job failed with exit code: $EXIT_CODE"
    echo "📋 Check logs above for error details"
    exit $EXIT_CODE
fi

echo ""
echo "============================================"
echo "✅ PIPELINE EXECUTION COMPLETE"
echo "🎯 Next: bash download_results.sh"
echo "============================================"
