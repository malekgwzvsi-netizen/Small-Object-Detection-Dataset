#!/usr/bin/env python3
"""下载 CAI-SWTB 小型风力发电机叶片数据集 (178MB)"""
import os, sys, subprocess
from pathlib import Path

DATASET_REF = "mohammadshekaramiz/small-wind-turbine-blade-dataset-cai-swtb"
TARGET_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = TARGET_DIR / "data" / "CAI_SWTB"
ZIP_NAME = "风力发电_CAI-SWTB_Dataset.zip"

def download():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    subprocess.run(["kaggle", "datasets", "download", "-d", DATASET_REF, "-p", str(DATA_DIR), "--unzip"], check=True)
    subprocess.run(["python", "-m", "zipfile", "-c", str(TARGET_DIR / ZIP_NAME), str(DATA_DIR)], check=True)
    print(f"下载完成: {DATA_DIR}")

if __name__ == "__main__":
    if "--dry-run" in sys.argv:
        print(f"[DRY-RUN] kaggle datasets download -d {DATASET_REF} -> {DATA_DIR}")
    else:
        download()
