#!/usr/bin/env python3
"""下载 DOTA-v1.5 遥感旋转框目标检测数据集 (2GB)"""
import os, sys, subprocess
from pathlib import Path

DATASET_REF = "pengxiaozhou/dota-v15"
TARGET_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = TARGET_DIR / "data" / "DOTA"
ZIP_NAME = "遥感图像_DOTA_Dataset.zip"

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
