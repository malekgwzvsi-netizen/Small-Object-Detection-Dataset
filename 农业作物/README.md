# 农业作物 (Agricultural Crops)

农业作物相关的图像数据集，用于作物检测、病虫害识别和生长监测等任务。

---

## Global Wheat Head Detection (GWHD) 2021

| 属性 | 说明 |
|------|------|
| 全称 | Global Wheat Head Detection 2021 |
| 论文 | David et al., "Global Wheat Head Detection 2021: An Improved Dataset for Benchmarking Wheat Head Detection Methods", Plant Phenomics, 2021 |
| DOI | 10.34133/2021/9846158 |
| 许可 | CC-BY 4.0 |
| 场景 | 小麦麦穗检测与计数 |
| 采集方式 | 地面拍摄 (RGB) |

### 数据集规模

| 指标 | 数值 |
|------|------|
| 图像数量 | 6,000+ 张 |
| 图像分辨率 | 1024 × 1024 像素 |
| 标注麦穗数 | 275,000+ 个 |
| 地理覆盖 | 11 个国家（欧洲、北美、亚洲、大洋洲、非洲） |
| 数据划分 | train (欧洲+加拿大) / val / test (北美、亚洲、大洋洲、非洲) |

### 标注格式

- 边界框格式: `[xmin, ymin, xmax, ymax]`
- 标注文件: `competition_train.csv`, `competition_val.csv`, `competition_test.csv`
- 元数据: `Metadata.csv`（包含 domain, country, location, development stage）

### 下载渠道

| 来源 | 链接 |
|------|------|
| Zenodo (官方) | https://doi.org/10.5281/zenodo.5092309 |
| Hugging Face | [Etienne-David/GlobalWheatHeadDataset2021](https://huggingface.co/datasets/Etienne-David/GlobalWheatHeadDataset2021) |
| Kaggle | [Global Wheat Detection](https://www.kaggle.com/c/global-wheat-detection) |

### 数据文件

```
农业作物/
├── README.md                         (数据集说明)
├── 全球小麦.txt                       (下载地址和引用信息)
└── data/                             (1.2 GB, Hugging Face Arrow格式缓存)
    └── Etienne-David___global_wheat_head_dataset2021/
        └── default/0.0.0/
            ├── dataset_info.json
            ├── *-train-*.arrow        (3655张训练图像)
            ├── *-validation.arrow     (1476张验证图像)
            └── *-test.arrow           (1381张测试图像)
```

### 使用方式 (Python)

```python
from datasets import load_dataset
dataset = load_dataset("Etienne-David/GlobalWheatHeadDataset2021")
# splits: 'train', 'validation', 'test'
```

### 适用任务

- 小麦麦穗检测 (Wheat Head Detection)
- 麦穗密度估计与计数
- 作物产量预估
- 小目标检测算法评估
