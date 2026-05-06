#!/usr/bin/env python3
"""
主控下载脚本 — 按顺序下载所有数据集

用法:
    python download_scripts/download_all.py            # 下载全部
    python download_scripts/download_all.py --dry-run  # 仅预览
    python download_scripts/download_all.py --category 水下图像  # 仅下载指定分类
"""

import os
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# 所有数据集注册表
DATASETS = {
    '风力发电检测': [
        {
            'name': 'Blade Delamination Detection',
            'script': '风力发电检测/download_scripts/download_blade_delam.py',
            'size': '15 MB',
        },
        {
            'name': 'CAI-SWTB Small Wind Turbine Blade',
            'script': '风力发电检测/download_scripts/download_cai_swtb.py',
            'size': '178 MB',
        },
    ],
    '工业缺陷检测': [
        {
            'name': 'NEU-DET Surface Defect',
            'script': '工业缺陷检测/download_scripts/download_neu_det.py',
            'size': '50 MB',
        },
        {
            'name': 'GC10-DET',
            'script': '工业缺陷检测/download_scripts/download_gc10det.py',
            'size': '971 MB',
        },
        {
            'name': 'Few-Shot Industrial Defect',
            'script': '工业缺陷检测/download_scripts/download_fsidd.py',
            'size': '2.5 GB',
        },
    ],
    '水下图像': [
        {
            'name': 'Aquarium COTS',
            'script': '水下图像/download_scripts/download_aquarium.py',
            'size': '70 MB',
        },
        {
            'name': 'Brackish Underwater',
            'script': '水下图像/download_scripts/download_brackish.py',
            'size': '181 MB',
        },
        {
            'name': 'URPC2020',
            'script': '水下图像/download_scripts/download_urpc2020.py',
            'size': '1.8 GB',
        },
    ],
    '遥感图像': [
        {
            'name': 'RSOD Dataset',
            'script': '遥感图像/download_scripts/download_rsod.py',
            'size': '296 MB',
        },
        {
            'name': 'VisDrone',
            'script': '遥感图像/download_scripts/download_visdrone.py',
            'size': '2.3 GB',
        },
        {
            'name': 'DOTA-v1.5',
            'script': '遥感图像/download_scripts/download_dota.py',
            'size': '2 GB',
        },
    ],
    '绝缘子检测': [
        {
            'name': 'CPLID (Kaggle备用源)',
            'script': '绝缘子检测/download_scripts/download_cplid_kaggle.py',
            'size': '409 MB',
        },
    ],
}


def run_script(script_path: str, dry_run: bool = False):
    """运行单个下载脚本"""
    full_path = BASE_DIR / script_path
    if not full_path.exists():
        print(f"  [跳过] 脚本不存在: {full_path}")
        return False

    if dry_run:
        cmd = [sys.executable, str(full_path), '--dry-run']
        result = subprocess.run(cmd, capture_output=True, text=True)
        print(f"  [DRY-RUN] {result.stdout.strip()}")
        return True
    else:
        print(f"  正在下载...")
        result = subprocess.run([sys.executable, str(full_path)])
        if result.returncode == 0:
            print(f"  [完成]")
            return True
        else:
            print(f"  [失败] 退出码: {result.returncode}")
            return False


def main():
    dry_run = '--dry-run' in sys.argv
    filter_category = None

    for i, arg in enumerate(sys.argv):
        if arg == '--category' and i + 1 < len(sys.argv):
            filter_category = sys.argv[i + 1]

    if dry_run:
        print("=" * 60)
        print("  数据集下载预览 (--dry-run)")
        print("=" * 60)

    categories = DATASETS.keys()
    if filter_category:
        if filter_category not in DATASETS:
            print(f"错误: 未知分类 '{filter_category}'")
            print(f"可用分类: {', '.join(DATASETS.keys())}")
            sys.exit(1)
        categories = [filter_category]

    total = 0
    success = 0

    for category in categories:
        print(f"\n{'#' * 40}")
        print(f"# {category}")
        print(f"{'#' * 40}")

        for ds in DATASETS[category]:
            total += 1
            print(f"\n[{ds['size']}] {ds['name']}")
            if run_script(ds['script'], dry_run):
                success += 1

    print(f"\n{'=' * 60}")
    if dry_run:
        print(f"  预览完成: {total} 个数据集待下载")
    else:
        print(f"  下载完成: {success}/{total} 成功")
    print(f"{'=' * 60}")


if __name__ == '__main__':
    main()
