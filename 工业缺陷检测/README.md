# 工业缺陷检测数据集

本目录包含用于工业产品表面缺陷检测和目标检测研究的公开数据集。

## 数据集列表

| 数据集 | 数据量 | 类别 | 格式 | 来源 | 大小 |
|--------|--------|------|------|------|------|
| NEU-DET | 1,800 张 | 6 类热轧带钢缺陷 | VOC XML | [Kaggle](https://www.kaggle.com/datasets/kaustubhdikshit/neu-surface-defect-database) | ~50 MB |
| GC10-DET | 2,300+ 张 | 10 类金属表面缺陷 | COCO JSON | [Kaggle](https://www.kaggle.com/datasets/alex000kim/gc10det) | ~971 MB |
| FSIDD | 多种工业产品 | 多类缺陷 (小样本) | — | [Kaggle](https://www.kaggle.com/datasets/aryashah2k/few-shot-industrial-defect-detection) | ~2.5 GB |

## 下载

```bash
# 下载全部
python download_scripts/download_all.py --category 工业缺陷检测

# 或分别下载
python download_scripts/download_neu_det.py
python download_scripts/download_gc10det.py
python download_scripts/download_fsidd.py
```

## 目录结构

```
工业缺陷检测/
├── README.md
├── download_scripts/
│   ├── download_neu_det.py
│   ├── download_gc10det.py
│   └── download_fsidd.py
└── data/                          (下载后生成, 不入 Git)
    ├── NEU-DET/
    ├── GC10-DET/
    └── FSIDD/
```

## 适用场景

- 金属表面缺陷检测 (划痕、裂纹、氧化等)
- 工业质检自动化
- 小样本缺陷检测与迁移学习
- 密集小目标检测 (缺陷通常占据图像很小区域)

## 参考文献

- NEU-DET: Song et al. "A Noise Robust Method Based on Completed Local Binary Patterns for Hot-rolled Steel Strip Surface Defects" Applied Surface Science, 2013
- GC10-DET: Lv et al. "GC10-DET: A Benchmark Dataset for Metal Surface Defect Detection" IEEE Access, 2020
