# 绝缘子检测 (Insulator Detection)

电力线路绝缘子及其缺陷的检测数据集，基于无人机航拍图像。

---

## CPLID - Chinese Power Line Insulator Dataset

| 属性 | 说明 |
|------|------|
| 来源 | 中国国家电网 (State Grid Corporation of China) |
| 论文 | Tao et al., "Detection of Power Line Insulator Defects Using Aerial Images Analyzed With Convolutional Neural Networks", IEEE TSMCS, 2018 |
| 制作方 | WANG Zi-Hao |
| 场景 | 电力线路绝缘子缺陷检测 |
| 采集方式 | 无人机航拍 (UAV) |
| 图像格式 | JPG |
| 标注格式 | VOC2007 XML 格式 |

### 数据集划分

| 子集 | 图像数 | 说明 |
|------|--------|------|
| Normal_Insulators | 600 张 | 正常绝缘子图像，由无人机实际拍摄 |
| Defective_Insulators | 248 张 | 缺陷绝缘子图像，通过数据增强合成 |

### 缺陷绝缘子合成流程

1. 使用 TVSeg 算法从少量原始图像中分割缺陷绝缘子
2. 使用仿射变换增强原始图像及掩码
3. 使用增强后的图像对训练 U-Net 分割网络
4. 使用训练好的 U-Net 分割其余图像
5. 将绝缘子合成到不同背景中

### 标注说明

- `Normal_Insulators/labels/`：仅包含绝缘子的标注信息
- `Defective_Insulators/labels/`：包含绝缘子及其缺陷位置的标注信息
  - `labels/insulator/`：绝缘子位置标注
  - `labels/defect/`：缺陷位置标注

### 数据文件

```
绝缘子检测/
├── CPLID/
│   └── InsulatorDataSet-master/
│       ├── README.md
│       ├── Defective_Insulators/
│       │   ├── defective_insulators_images.zip   (55 MB, 248张)
│       │   └── labels/
│       └── Normal_Insulators/
│           ├── normal_insulators_images.zip       (336 MB, 600张)
│           └── labels/
└── InsulatorDataSet-master.zip                    (391 MB, 原始完整包)
```
