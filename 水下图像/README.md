# 水下图像数据集

本目录包含用于水下目标检测和图像复原研究的公开数据集。

## 数据集列表

| 数据集 | 数据量 | 类别 | 格式 | 来源 | 大小 |
|--------|--------|------|------|------|------|
| Aquarium COTS | 638 张 | 7 类水生生物 | YOLO TXT | [Kaggle](https://www.kaggle.com/datasets/slavkoprytula/aquarium-data-cots) | ~70 MB |
| Brackish | 14,518 张 | 6 类水下生物 | COCO JSON | [Kaggle](https://www.kaggle.com/datasets/aalborguniversity/brackish-dataset) | ~181 MB |
| URPC2020 | 4,758 张 | 4 类水下目标 | COCO JSON | [Kaggle](https://www.kaggle.com/datasets/lywang777/urpc2020) | ~1.8 GB |

## 下载

```bash
# 下载全部
python download_scripts/download_all.py --category 水下图像

# 或分别下载
python download_scripts/download_aquarium.py
python download_scripts/download_brackish.py
python download_scripts/download_urpc2020.py
```

## 目录结构

```
水下图像/
├── README.md
├── download_scripts/
│   ├── download_aquarium.py
│   ├── download_brackish.py
│   └── download_urpc2020.py
└── data/                          (下载后生成, 不入 Git)
    ├── Aquarium/
    ├── Brackish/
    └── URPC2020/
```

## 适用场景

- 水下生物检测与计数
- 水下机器人视觉竞赛
- 浑浊水质小目标检测
- 水下图像增强与复原

## 参考文献

- URPC: Underwater Robot Picking Contest
- Brackish: Pedersen et al. "Detection of Marine Animals in a New Underwater Dataset" 2019
