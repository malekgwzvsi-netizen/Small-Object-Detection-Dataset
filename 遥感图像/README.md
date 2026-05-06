# 遥感图像数据集

本目录包含用于遥感图像目标检测和无人机视角小目标检测研究的公开数据集。

## 数据集列表

| 数据集 | 数据量 | 类别 | 格式 | 来源 | 大小 |
|--------|--------|------|------|------|------|
| RSOD | 976 张 | 4 类 (飞机/操场/立交桥/油罐) | VOC XML | [Kaggle](https://www.kaggle.com/datasets/hoseinyousefiya/rsod-dataset-original) | ~296 MB |
| VisDrone | 10,209 张 | 10 类 | COCO JSON | [Kaggle](https://www.kaggle.com/datasets/banuprasadb/visdrone-dataset) | ~2.3 GB |
| DOTA-v1.5 | 2,806 张 | 16 类 | DOTA TXT | [Kaggle](https://www.kaggle.com/datasets/pengxiaozhou/dota-v15) | ~2 GB |

## 下载

```bash
# 下载全部
python download_scripts/download_all.py --category 遥感图像

# 或分别下载
python download_scripts/download_rsod.py
python download_scripts/download_visdrone.py
python download_scripts/download_dota.py
```

## 目录结构

```
遥感图像/
├── README.md
├── download_scripts/
│   ├── download_rsod.py
│   ├── download_visdrone.py
│   └── download_dota.py
└── data/                          (下载后生成, 不入 Git)
    ├── RSOD/
    ├── VisDrone/
    └── DOTA/
```

## 适用场景

- 无人机航拍小目标检测
- 遥感图像目标识别
- 密集小目标检测 (VisDrone 为典型基准)
- 旋转框 (OBB) 目标检测

## 参考文献

- RSOD: Long et al. "Accurate Object Localization in Remote Sensing Images Based on Convolutional Neural Networks" IEEE TGRS, 2017
- VisDrone: Zhu et al. "Vision Meets Drones: A Challenge" arXiv:1804.07437, 2018
- DOTA: Xia et al. "DOTA: A Large-scale Dataset for Object Detection in Aerial Images" CVPR 2018
