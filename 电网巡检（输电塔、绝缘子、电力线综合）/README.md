# 电网巡检 (Power Grid Inspection)

输电塔、绝缘子、电力线及其隐患目标的综合检测数据集，基于无人机航拍图像。

---

## 数据集概览

| 数据集 | 规模 | 任务 | 格式 |
|--------|------|------|------|
| FOTL_Drone | 1,495 张标注图像 | 输电线路异物检测 (6类) | YOLO |
| InsPLAD | 10,607 张, 17类 | 绝缘子检测+缺陷分类+异常检测 | COCO |
| MPID | 多类绝缘子合并数据集 | 绝缘子检测 (玻璃/陶瓷/复合) | YOLOv7 |
| STN_PLAD | 944 MB | 输电塔与电力线检测与分割 | COCO |
| TLID | 712 张, 816 标注框 | 绝缘子缺陷检测 (损伤/脱落) | COCO |
| TTPLA | 1,243 张原始图像 | 输电塔和电力线检测与分割 | COCO |

---

## FOTL_Drone - Foreign Object on Transmission Lines

| 属性 | 说明 |
|------|------|
| 来源 | YOLOv8_BiFPN 论文 (Changping Li et al.) |
| 论文 | "An End-to-End Foreign Object Detection on Transmission Lines from Drone-view Images" |
| 图像数 | 1,495 张无人机航拍图像 |
| 标注类别 | 6 类输电线路隐患目标 |
| 模型性能 | YOLOv8+BiFPN: mAP@0.50 = 89.6%, AP = 90.2% |
| 存储大小 | 22 MB (仅代码，数据集见 InsPLAD) |

### 6 类隐患目标

输电线路上的异物类型，包括鸟巢、风筝等常见的造成电力中断的隐患物体。

### 数据文件

```
FOTL_Drone/                          (22 MB, YOLOv8_BiFPN 代码仓库)
├── data.yaml                        (数据集配置)
├── setup.py / setup.cfg
├── requirements.txt
├── ultralytics/                     (核心代码)
├── docs/                            (文档)
├── examples/                        (推理示例)
├── img/                             (论文图表)
└── tests/                           (测试)
```

---

## InsPLAD - Insulator Power Line Aerial Dataset

| 属性 | 说明 |
|------|------|
| 来源 | InsPLAD 研究项目 |
| 场景 | 绝缘子缺陷检测与异常检测 |
| 任务类型 | 目标检测 / 缺陷分类 / 异常检测 |

### 子数据集

| 子集 | 大小 | 任务 |
|------|------|------|
| InsPLAD-det | 4.1 GB | 绝缘子目标检测 (Object Detection) |
| InsPLAD-fault (supervised) | 835 MB | 有监督绝缘子缺陷分类 |
| InsPLAD-fault (unsupervised) | 1.1 GB | 无监督绝缘子异常检测 |

### 数据文件

```
InsPLAD/
└── InsPLAD/
    ├── InsPLAD-det.zip                           (4.1 GB)
    └── InsPLAD-fault/
        ├── supervised_fault_classification.zip    (835 MB)
        └── unsupervised_anomaly_detection.zip     (1.1 GB)
```

---

## MPID - Merged Public Insulator Dataset

| 属性 | 说明 |
|------|------|
| 来源 | 开源绝缘子合并数据集 |
| 场景 | 多类型绝缘子检测 |
| 类型 | 玻璃、陶瓷、复合绝缘子 |
| 标注格式 | YOLOv7 格式 |
| 许可 | CC BY 4.0 |

### 说明

MPID 通过合并多个公开绝缘子数据集构建，涵盖不同时间、季节、天气、光照、角度、相机和地区的绝缘子图像。包含正常和有异常的绝缘子。

### 获取方式

Google Drive: https://drive.google.com/drive/folders/1HfByI7MaTWUkrbozej27tye3aAKKJQMy

### 数据文件

```
MPID/
└── MPID-main/
    └── README.md                                   (数据集说明)
```

---

## STN_PLAD - Same Transmission Network Power Line Aerial Dataset

| 属性 | 说明 |
|------|------|
| 来源 | SIBGRAPI 2021 论文 |
| 论文 | Vieira-e-Silva et al., "STN PLAD: A Dataset for Multi-Size Power Line Assets Detection in High-Resolution UAV Images" |
| 场景 | 输电塔和电力线检测 |
| 存储文件 | `plad.zip` (944 MB) |

### 数据文件

```
STN_PLAD/
└── plad.zip                                       (944 MB)
```

---

## TLID - Transmission Line Insulation Defect Dataset

| 属性 | 说明 |
|------|------|
| 来源 | 华北电力大学 (NCEPU) 电力视觉研究中心 |
| 图像数 | 712 张 |
| 标注框数 | 816 个 |
| 绝缘子材料 | 陶瓷、复合、玻璃 (3种) |
| 背景场景 | 田野、雪地、沙漠等 (7种) |
| 视角 | 近距离 (大尺度特征) + 远距离 (小尺度特征) |
| 缺陷类型 | 损伤 (damage) + 脱落 (drop) |

### 说明

TLID 是专门为绝缘子缺陷检测设计的数据集，相比 CPLID (合成缺陷) 和 STN PLAD (单一背景)，TLID 包含了多种真实环境下的绝缘子缺陷样本。

### 数据文件

```
TLID/
└── TLID-Dataset-main/
    ├── README.md                                   (数据集说明)
    └── images/                                     (论文图表)
```

---

## TTPLA - Transmission Towers and Power Lines Aerial Dataset

| 属性 | 说明 |
|------|------|
| 来源 | ACCV 2020 论文 |
| 论文 | Abdelfattah et al., "TTPLA: An Aerial-Image Dataset for Detection and Segmentation of Transmission Towers and Power Lines", ACCV 2020 |
| 图像数 | 1,243 张航拍图像 |
| 标注格式 | COCO JSON 格式 (像素级标注) |
| 分辨率 | 支持 550×550 / 640×360 / 700×700 |
| 模型 | YOLACT (ResNet50/ResNet101 骨干网络) |
| 存储文件 | `data_original_size_v1.zip` (4.2 GB) |

### 任务

- 输电塔 (Transmission Tower, TT) 检测与分割
- 电力线 (Power Line, PL) 检测与分割

### 训练数据划分

提供 `train.txt` / `val.txt` / `test.txt` 划分文件，用于复现论文结果。

### 数据文件

```
TTPLA/
├── data_original_size_v1.zip                      (4.2 GB)
├── LICENSE
├── README.md
├── scripts/                                       (数据预处理脚本)
├── splitting_dataset_txt/                         (train/val/test 划分)
└── ttpla_samples/                                 (样本图像)
```

---

## 整体目录结构

```
电网巡检（输电塔、绝缘子、电力线综合）/
├── FOTL_Drone/           (22 MB,  YOLOv8_BiFPN 代码 + 6类异物检测模型)
├── InsPLAD/              (6.0 GB, 绝缘子检测+缺陷+异常检测综合数据集)
├── InsPLAD-paper/        (6.8 MB, InsPLAD 论文仓库 - 文档和图表)
├── MPID/                 (2.7 KB, MPID 说明文档 - 数据集需从 Google Drive 下载)
├── STN_PLAD/             (944 MB, 输电塔/电力线检测)
├── TLID/                 (611 KB, TLID 说明文档和图表 - 数据集需联系 NCEPU)
├── TTPLA/                (4.3 GB, 输电塔/电力线检测与分割)
│
├── InsPLAD-main.zip      (6.8 MB, 论文仓库原始包)
├── MPID-main.zip         (2.7 KB, 说明文档原始包)
└── TLID-Dataset-main.zip (611 KB, 说明文档原始包)
```

## 引用

- **FOTL_Drone / YOLOv8_BiFPN**: Li C. et al., "An End-to-End Foreign Object Detection on Transmission Lines from Drone-view Images"
- **InsPLAD**: Vieira-e-Silva A.L.B. et al., "InsPLAD: A Dataset and Benchmark for Power Line Asset Inspection in UAV Images", IJRS, 2023
- **MPID**: "MPID: An Open-Source Insulator Dataset for UAV Inspection of Power Lines"
- **STN PLAD**: Vieira-e-Silva A.L.B. et al., "STN PLAD: A Dataset for Multi-Size Power Line Assets Detection in High-Resolution UAV Images", SIBGRAPI 2021
- **TLID**: "Towards Defect Detection of Transmission Line Insulator", NCEPU
- **TTPLA**: Abdelfattah R. et al., "TTPLA: An Aerial-Image Dataset for Detection and Segmentation of Transmission Towers and Power Lines", ACCV 2020
