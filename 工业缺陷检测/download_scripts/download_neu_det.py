#!/usr/bin/env python3
"""下载 NEU-DET 热轧带钢表面缺陷数据集"""
import os, sys, subprocess, shutil
from pathlib import Path

DATASET_REF = "kaustubhdikshit/neu-surface-defect-database"
TARGET_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = TARGET_DIR / "data" / "NEU-DET"
ZIP_NAME = "工业缺陷检测_NEU-DET_Dataset.zip"

def download():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    subprocess.run(["kaggle", "datasets", "download", "-d", DATASET_REF, "-p", str(DATA_DIR), "--unzip"], check=True)
    # 打包为 zip
    subprocess.run(["python", "-m", "zipfile", "-c", str(TARGET_DIR / ZIP_NAME), str(DATA_DIR)], check=True)
    print(f"下载完成: {DATA_DIR}")

if __name__ == "__main__":
    if "--dry-run" in sys.argv:
        print(f"[DRY-RUN] kaggle datasets download -d {DATASET_REF} -> {DATA_DIR}")
    else:
        download()
