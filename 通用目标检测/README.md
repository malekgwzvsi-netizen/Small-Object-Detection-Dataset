# 通用目标检测 (General Object Detection)

通用目标检测基准数据集，用于图像分类、目标检测与语义分割任务。

---

## PASCAL VOC 2012

| 属性 | 说明 |
|------|------|
| 来源 | Visual Object Classes Challenge 2012 |
| 类别数 | 20 个目标类别 |
| 任务 | 分类、检测、分割 |

### 数据集结构

| 目录 | 数量 | 说明 |
|------|------|------|
| JPEGImages | 22,951 张 | 原始图像（已压缩为 zip） |
| Annotations | 17,137 个 | VOC XML 格式标注 |
| ImageSets | 多个子目录 | train/val/test 划分列表 |
| SegmentationClass | - | 语义分割标注 |
| SegmentationObject | - | 实例分割标注 |

### 20 个目标类别

```
人: aeroplane, bicycle, bird, boat, bottle, bus, car, cat, chair,
    cow, diningtable, dog, horse, motorbike, person, pottedplant,
    sheep, sofa, train, tvmonitor
```

### 数据文件

```
通用目标检测/
├── COCO/
│   └── coco_val2017.zip                (未完成下载, 16MB/1GB)
└── VOC/
    ├── VOCtrainval_11-May-2012.tar     (1.9 GB, 原始压缩包)
    └── VOCdevkit/VOC2012/
        ├── JPEGImages.zip              (1.8 GB, 22,951张图像)
        ├── Annotations/                (60 MB, 17,137个标注)
        ├── ImageSets/
        ├── SegmentationClass/
        └── SegmentationObject/
```

---

## MS COCO

| 属性 | 说明 |
|------|------|
| 来源 | Microsoft Common Objects in Context |
| 类别数 | 80 个目标类别 |
| 任务 | 检测、分割、关键点、描述 |

### 下载方式

由于网络限制，自动下载速度较慢。建议手动从以下渠道获取：

```bash
# 方式1: 从 COCO 官方下载 (需要稳定网络)
wget http://images.cocodataset.org/zips/val2017.zip

# 方式2: 使用 gsutil (Google Cloud)
gsutil -m cp -r gs://images.cocodataset.org/val2017.zip .

# 方式3: Kaggle API
kaggle datasets download -d awsaf49/coco-2017-dataset
```

### 标注文件

标注文件需单独下载（约 200MB）：
```bash
wget http://images.cocodataset.org/annotations/annotations_trainval2017.zip
```
