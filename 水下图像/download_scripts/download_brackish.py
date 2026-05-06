#!/usr/bin/env python3
"""下载 Brackish 水下目标检测数据集 (COCO格式, 181MB)"""
import os, sys, subprocess
from pathlib import Path

DATASET_REF = "aalborguniversity/brackish-dataset"
TARGET_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = TARGET_DIR / "data" / "Brackish"
ZIP_NAME = "水下图像_Brackish_Dataset.zip"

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
