"""
🔹 Data Extraction Script for Hadoop 4-Store Processing
🔹 Extracts Stores 1, 2, 3, 4 from Kaggle dataset
🔹 Prepares data for HDFS upload
"""

import os
import pandas as pd
import kagglehub
from pathlib import Path

# Configuration
STORES_TO_EXTRACT = [1, 2, 3, 4]
OUTPUT_DIR = Path("hadoop_data")
OUTPUT_DIR.mkdir(exist_ok=True)

print("=" * 70)
print("🔹 BDA_TSA: 4-Store Data Extraction for Hadoop")
print("=" * 70)

# Step 1: Download dataset from Kaggle
print("\n[1/5] 📥 Downloading Kaggle dataset...")
try:
    # Use the CORRECT Corporación Favorita dataset (same as your notebooks)
    path = kagglehub.dataset_download("ruiyuanfan/corporacin-favorita-grocery-sales-forecasting")
    print(f"✅ Dataset path: {path}")
except Exception as e:
    # Fallback: Search for train.csv in existing cache
    print(f"⚠️  Download failed: {e}")
    print("⚠️  Using cached dataset from previous runs...")
    cache_base = Path.home() / ".cache" / "kagglehub" / "datasets"
    
    # Search for train.csv in cache
    train_files = list(cache_base.rglob("train.csv"))
    if train_files:
        path = str(train_files[0].parent)
        print(f"✅ Found cached dataset at: {path}")
    else:
        print("❌ Error: No cached dataset found!")
        print("   Please manually download 'Corporación Favorita Grocery Sales' from Kaggle")
        exit(1)

print(f"✅ Dataset path: {path}")

# Step 2: Load training data
print("\n[2/5] 📊 Loading train.csv...")
train_path = os.path.join(path, "train.csv")

if not os.path.exists(train_path):
    print(f"❌ Error: train.csv not found at {train_path}")
    print("   Searching for train.csv in subdirectories...")
    
    # Search subdirectories
    for root, dirs, files in os.walk(path):
        if "train.csv" in files:
            train_path = os.path.join(root, "train.csv")
            print(f"✅ Found at: {train_path}")
            break
    else:
        print("❌ Could not find train.csv anywhere!")
        exit(1)

train_df = pd.read_csv(train_path, low_memory=False)
print(f"✅ Total rows: {len(train_df):,}")
print(f"✅ Columns: {list(train_df.columns)}")

# Step 3: Filter for stores 1-4
print(f"\n[3/5] 🔍 Filtering for stores {STORES_TO_EXTRACT}...")

# Check which column name is used (store_nbr or Store)
if 'store_nbr' in train_df.columns:
    store_col = 'store_nbr'
elif 'Store' in train_df.columns:
    store_col = 'Store'
    print("   ⚠️  Using 'Store' column (Rossmann dataset)")
else:
    print(f"❌ Error: No store column found! Available columns: {list(train_df.columns)}")
    exit(1)

filtered_df = train_df[train_df[store_col].isin(STORES_TO_EXTRACT)]
print(f"✅ Filtered rows: {len(filtered_df):,}")
print(f"   - Store 1: {len(filtered_df[filtered_df[store_col]==1]):,} rows")
print(f"   - Store 2: {len(filtered_df[filtered_df[store_col]==2]):,} rows")
print(f"   - Store 3: {len(filtered_df[filtered_df[store_col]==3]):,} rows")
print(f"   - Store 4: {len(filtered_df[filtered_df[store_col]==4]):,} rows")

# Step 4: Save filtered training data
print("\n[4/5] 💾 Saving train_stores_1_4.csv...")
output_train = OUTPUT_DIR / "train_stores_1_4.csv"
filtered_df.to_csv(output_train, index=False)
file_size_mb = os.path.getsize(output_train) / (1024 * 1024)
print(f"✅ Saved: {output_train} ({file_size_mb:.2f} MB)")

# Step 5: Copy support files
print("\n[5/5] 📋 Copying support files...")

# Map of possible filenames for each support file
support_file_map = {
    "oil.csv": ["oil.csv", "OIL.csv"],
    "holidays_events.csv": ["holidays_events.csv", "holidays.csv", "HOLIDAYS.csv"],
    "stores.csv": ["stores.csv", "STORES.csv", "store.csv"],
    "items.csv": ["items.csv", "ITEMS.csv"]
}

for target_name, possible_names in support_file_map.items():
    found = False
    for filename in possible_names:
        src = os.path.join(path, filename)
        if os.path.exists(src):
            dst = OUTPUT_DIR / target_name
            df_support = pd.read_csv(src)
            df_support.to_csv(dst, index=False)
            print(f"   ✅ {target_name}: {len(df_support):,} rows (from {filename})")
            found = True
            break
    
    if not found:
        print(f"   ⚠️  {target_name}: Not found (skipping)")

# Summary
print("\n" + "=" * 70)
print("✅ DATA EXTRACTION COMPLETE")
print("=" * 70)
print(f"📁 Output directory: {OUTPUT_DIR.absolute()}")
print(f"📊 Total files created: {len(list(OUTPUT_DIR.glob('*.csv')))}")
print(f"🎯 Ready for WSL transfer and HDFS upload")
print("\n💡 Next steps:")
print("   1. Open WSL terminal")
print("   2. Run: bash transfer_to_wsl.sh")
print("=" * 70)
