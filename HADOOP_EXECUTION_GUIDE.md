# 🚀 HADOOP 4-STORE EXECUTION GUIDE

## 📌 OVERVIEW
This guide executes the complete Hadoop-based distributed processing pipeline for 4 stores (1, 2, 3, 4) on your Docker Hadoop cluster.

**⏱️ Estimated Total Time:** 20-30 minutes  
**📊 Data Volume:** ~6 million rows  
**🎯 Output:** Processed features in Parquet format + Summary metrics

**📂 File Organization:**
- Windows root: `extract_4_stores.py` (data extraction)
- `hadoop_process/`: All WSL execution scripts and documentation

---

## ✅ PRE-FLIGHT CHECKLIST

Before starting, verify:
- [ ] Docker containers running (namenode, datanode, python-lab, resourcemanager)
- [ ] HDFS healthy (926 GB available)
- [ ] Windows project directory intact (`D:\Academics (D)\SEM-6\PROJECTS\BDA_TSA`)
- [ ] WSL accessible from Windows
- [ ] At least 10 GB free disk space

---

## 🔄 EXECUTION FLOW

```
Windows PowerShell → Extract Data → WSL Transfer → HDFS Upload → Spark Processing → Results Download → Windows Backup
```

---

## 📝 STEP-BY-STEP INSTRUCTIONS

### **STEP 1: Extract 4-Store Data (Windows PowerShell)**

**WHERE:** Windows PowerShell  
**TIME:** ~3-5 minutes

```powershell
# Navigate to project directory
cd "D:\Academics (D)\SEM-6\PROJECTS\BDA_TSA"

# Activate conda environment
conda activate bda_tsa_env

# Run extraction script
python extract_4_stores.py
```

**✅ Expected Output:**
```
✅ DATA EXTRACTION COMPLETE
📁 Output directory: D:\Academics (D)\SEM-6\PROJECTS\BDA_TSA\hadoop_data
📊 Total files created: 5
🎯 Ready for WSL transfer and HDFS upload
```

**📂 Files Created:**
- `hadoop_data/train_stores_1_4.csv` (~200-300 MB)
- `hadoop_data/oil.csv`
- `hadoop_data/holidays_events.csv`
- `hadoop_data/stores.csv`
- `hadoop_data/items.csv`

---

### **STEP 2: Setup WSL Environment (WSL Terminal)**

**WHERE:** WSL (Ubuntu)  
**TIME:** ~1 minute

```bash
# Navigate to your Hadoop workspace
cd ~/CB.SC.U4AIE23247

# Copy scripts from Windows hadoop_process folder
cp /mnt/d/Academics\ \(D\)/SEM-6/PROJECTS/BDA_TSA/hadoop_process/*.sh .
cp /mnt/d/Academics\ \(D\)/SEM-6/PROJECTS/BDA_TSA/hadoop_process/feature_engineering_spark.py .

# Make scripts executable
chmod +x *.sh

# Create directory structure
bash setup_wsl_dirs.sh
```

**✅ Expected Output:**
```
✅ Directory structure created:
   ~/CB.SC.U4AIE23247/bda_tsa_hadoop/
   ├── data/
   ├── output/
   ├── scripts/
   └── logs/
```

---

### **STEP 3: Transfer Data to WSL (WSL Terminal)**

**WHERE:** WSL (Ubuntu)  
**TIME:** ~2 minutes

```bash
# Transfer data from Windows to WSL
bash transfer_to_wsl.sh
```

**✅ Expected Output:**
```
✅ Transfer complete!
📊 Files in WSL data directory:
-rw-r--r-- 1 sanggitsaaran sanggitsaaran 250M train_stores_1_4.csv
-rw-r--r-- 1 sanggitsaaran sanggitsaaran  30K oil.csv
-rw-r--r-- 1 sanggitsaaran sanggitsaaran  12K holidays_events.csv
-rw-r--r-- 1 sanggitsaaran sanggitsaaran   2K stores.csv
-rw-r--r-- 1 sanggitsaaran sanggitsaaran 150K items.csv
```

---

### **STEP 4: Move Scripts to Hadoop Directory (WSL Terminal)**

**WHERE:** WSL (Ubuntu)  
**TIME:** ~10 seconds

```bash
# Move Spark script to correct location
mv feature_engineering_spark.py ~/CB.SC.U4AIE23247/bda_tsa_hadoop/scripts/
```

---

### **STEP 5: Upload to HDFS (WSL Terminal)**

**WHERE:** WSL (Ubuntu)  
**TIME:** ~3-5 minutes

```bash
# Upload data to HDFS
bash upload_to_hdfs.sh
```

**✅ Expected Output:**
```
✅ HDFS Upload Complete
📊 HDFS Contents:
-rw-r--r--   1 root supergroup 250000000 2026-01-18 08:30 /bda_tsa/raw/train_stores_1_4.csv
-rw-r--r--   1 root supergroup     30000 2026-01-18 08:30 /bda_tsa/raw/oil.csv
...
```

**🌐 Verify in Browser:**
Open http://localhost:9870 → Utilities → Browse the file system → Navigate to `/bda_tsa/raw/`

---

### **STEP 6: Run Spark Pipeline (WSL Terminal)**

**WHERE:** WSL (Ubuntu)  
**TIME:** ~10-15 minutes (this is the main processing step)

```bash
# Execute Spark pipeline
bash run_spark_pipeline.sh
```

**✅ Expected Output (during execution):**
```
[1/8] ⚡ Initializing Spark Session...
✅ Spark Version: 3.5.0
[2/8] 📥 Loading data from HDFS...
✅ Train data: 6,000,000 rows
[3/8] 📅 Creating date features...
✅ Date features created
[4/8] 🛢️  Processing oil prices...
✅ Oil prices processed
[5/8] 🎉 Processing holidays...
✅ Holidays processed
[6/8] 🔗 Joining data sources...
✅ Merged dataset: 6,000,000 rows
[7/8] 🔄 Creating lag features...
✅ Lag features created
✅ Final dataset: 5,832,000 rows
[8/8] 💾 Saving processed features to HDFS...
✅ Saved to: hdfs://namenode:8020/bda_tsa/processed/features_4stores.parquet

[BONUS] 📊 Generating summary metrics...
+----------+------------+-----------+------------------+
|store_nbr |unique_items|total_sales|avg_sales         |
+----------+------------+-----------+------------------+
|1         |3800        |45000000.0 |7.8               |
|2         |3750        |42000000.0 |7.3               |
|3         |3820        |46000000.0 |8.1               |
|4         |3790        |44000000.0 |7.6               |
+----------+------------+-----------+------------------+

✅ SPARK PROCESSING COMPLETE!
```

**⚠️ If errors occur:**
- Check HDFS web UI for file existence
- Verify Docker containers are healthy: `docker ps`
- Check logs: `docker logs python-lab`

---

### **STEP 7: Download Results (WSL Terminal)**

**WHERE:** WSL (Ubuntu)  
**TIME:** ~2-3 minutes

```bash
# Download processed data from HDFS
bash download_results.sh
```

**✅ Expected Output:**
```
✅ DOWNLOAD COMPLETE
📁 WSL Location: ~/CB.SC.U4AIE23247/bda_tsa_hadoop/output
📁 Windows Location: D:\Academics (D)\SEM-6\PROJECTS\BDA_TSA\hadoop_output

📊 Files:
drwxr-xr-x features_4stores.parquet/
-rw-r--r-- summary_metrics.csv
```

---

### **STEP 8: Verify Results (Windows PowerShell)**

**WHERE:** Windows PowerShell  
**TIME:** ~1 minute

```powershell
# Navigate to output directory
cd "D:\Academics (D)\SEM-6\PROJECTS\BDA_TSA\hadoop_output"

# List files
dir

# View summary (optional)
Get-Content summary_metrics.csv\*.csv | Select-Object -First 10
```

---

## 🔒 DATA PERSISTENCE

**IMPORTANT:** Your HDFS data is preserved in Docker volumes!

- ✅ **Safe:** `docker-compose stop` or `docker-compose down`
- ❌ **Dangerous:** `docker-compose down -v` (deletes volumes!)

**For detailed data preservation guide, see:** [`HDFS_DATA_PERSISTENCE.md`](HDFS_DATA_PERSISTENCE.md)

---

## 📊 EXPECTED FINAL OUTPUTS

### **In HDFS:**
```
/bda_tsa/
├── raw/
│   ├── train_stores_1_4.csv
│   ├── oil.csv
│   ├── holidays_events.csv
│   ├── stores.csv
│   └── items.csv
└── processed/
    ├── features_4stores.parquet/
    │   ├── store_nbr=1/
    │   ├── store_nbr=2/
    │   ├── store_nbr=3/
    │   └── store_nbr=4/
    └── summary_metrics.csv/
```

### **In Windows:**
```
D:\Academics (D)\SEM-6\PROJECTS\BDA_TSA\hadoop_output\
├── features_4stores.parquet/
│   ├── store_nbr=1/
│   │   └── part-*.parquet
│   ├── store_nbr=2/
│   │   └── part-*.parquet
│   ├── store_nbr=3/
│   │   └── part-*.parquet
│   └── store_nbr=4/
│       └── part-*.parquet
└── summary_metrics.csv
```

---

## 🎯 FACULTY DEMONSTRATION POINTS

### **1. Distributed Processing Proof:**
```
"Sir, our Hadoop cluster processed 4 stores (6M rows) using distributed 
Window functions. Each store's lag features were computed in parallel 
partitions, demonstrating true Big Data scalability."
```

### **2. HDFS Storage:**
```
"Data is stored in HDFS with replication factor 1. In production, 
replication factor 3 ensures fault tolerance across multiple DataNodes."
```

### **3. Parquet Partitioning:**
```
"Output is partitioned by store_nbr, enabling efficient per-store 
queries and parallel reads in downstream applications."
```

### **4. Comparison with Local:**
```
LOCAL (Spark):     1 store,  1.5M rows, 4GB RAM
HADOOP (Cluster):  4 stores, 6.0M rows, distributed processing
```

---

## 🛠️ TROUBLESHOOTING

### **Issue: "No such file or directory" in HDFS**
```bash
# Recreate HDFS directories
docker exec -it namenode hdfs dfs -mkdir -p /bda_tsa/raw
docker exec -it namenode hdfs dfs -mkdir -p /bda_tsa/processed
```

### **Issue: Spark job hangs at "Creating lag features"**
- **Reason:** Window functions are compute-intensive
- **Solution:** Wait 5-10 minutes (normal for 6M rows)
- **Monitor:** Check YARN UI at http://localhost:8088

### **Issue: Python-lab container not found**
```bash
# Check container status
docker ps -a | grep python-lab

# Restart if needed
docker-compose restart python-lab
```

---

## 🧹 CLEANUP (OPTIONAL)

After review/demo, to free up space:

```bash
# Remove HDFS data
docker exec -it namenode hdfs dfs -rm -r /bda_tsa

# Remove WSL files
rm -rf ~/CB.SC.U4AIE23247/bda_tsa_hadoop

# Stop containers (data preserved in volumes)
docker-compose stop

# OR remove containers but keep volumes (data safe)
docker-compose down
```

**⚠️ NEVER use `docker-compose down -v` unless you want to delete HDFS data!**

**⚠️ This does NOT affect your original Windows project files!**

---

## 📚 RELATED DOCUMENTATION

- [`HDFS_DATA_PERSISTENCE.md`](HDFS_DATA_PERSISTENCE.md) - How to preserve HDFS data across restarts
- [`hadoop_process/README.md`](hadoop_process/README.md) - Quick reference for all scripts
- [`extract_4_stores.py`](extract_4_stores.py) - Data extraction script (Windows)

---

## ✅ SUCCESS CRITERIA

You've successfully completed the pipeline when:
- [ ] All 5 CSV files uploaded to HDFS
- [ ] Spark job completed without errors
- [ ] Parquet files exist for all 4 stores
- [ ] Summary metrics CSV generated
- [ ] Results backed up to Windows

---

**🎉 CONGRATULATIONS!** You've demonstrated distributed Big Data processing with Hadoop, Spark, and HDFS!
