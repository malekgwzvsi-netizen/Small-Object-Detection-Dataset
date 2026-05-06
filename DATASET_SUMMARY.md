# 小目标检测数据集汇总

> 更新时间: 2026-05-06
> 数据集总数: 26

## 总览

| 分类 | 数据集名称 | 数据量 | 类别数 | 标注数 | 适用场景 | 标注格式 | 来源 | 获取方式 |
|------|-----------|--------|--------|--------|---------|---------|------|---------|
| 农业作物 | GWHD 2021 | 6,512 张 | 1 类 | 275,000+ | 小麦麦穗密集小目标 | CSV | [Zenodo](https://zenodo.org/record/5092309) | 已有 (Arrow) |
| 电网巡检 | FOTL_Drone | — | 6 类 | — | 输电线路异物检测 | YOLO | [GitHub](https://github.com/tctco/FOTL_Drone) | 已有 |
| 电网巡检 | InsPLAD | 10,607 张 | 17 类 | ~50,000 | 绝缘子综合检测/分类/异常 | VOC/COCO | [GitHub](https://github.com/andreluizbvs/InsPLAD) | 下载脚本 |
| 电网巡检 | MPID | 合并多源 | 多类 | — | 多类绝缘子合并检测 | YOLO | [GitHub](https://github.com/midasitc/mpid) | 下载脚本 |
| 电网巡检 | STN_PLAD | — | — | — | 输电塔/电力线多尺度检测 | YOLO | [Kaggle](https://www.kaggle.com/datasets/) | 已有 |
| 电网巡检 | TLID | 712 张 | 2 类 | ~1,000 | 绝缘子缺陷(损伤/脱落) | VOC | [GitHub](https://github.com/microsoft/TLID) | 已有 |
| 电网巡检 | TTPLA | 1,243 张 | 2 类 | ~7,000 | 输电塔/电力线检测与分割 | JSON | [GitHub](https://github.com/R3ab/ttpla_dataset) | 已有 |
| 绝缘子检测 | CPLID | 848 张 | 2 类 | ~5,000 | 绝缘子检测/缺陷(合成) | VOC XML | [Kaggle](https://www.kaggle.com/datasets/elmforest/cplid-insulator) | 已有 + Kaggle备用 |
| 通用目标检测 | PASCAL VOC 2012 | 22,951 张 | 20 类 | ~50,000 | 通用目标检测基准 | VOC XML | [Official](http://host.robots.ox.ac.uk/pascal/VOC/) | 已有 |
| 通用目标检测 | MS COCO 2017 | 5,000 张(val) | 80 类 | ~40,000 | 通用目标检测基准 | COCO JSON | [Official](https://cocodataset.org/) | 下载脚本 |
| 风力发电检测 | DTU Wind Turbine | ~2,000 张 | — | — | 风机叶片缺陷检测 | — | [DTU](https://data.dtu.dk/) | 已有 |
| 风力发电检测 | Blade Delamination | — | 2 类 | — | 叶片分层缺陷 | — | [Kaggle](https://www.kaggle.com/datasets/ziya07/wind-turbine-blade-delamination-detection-dataset) | 下载脚本 |
| 风力发电检测 | CAI-SWTB | — | — | — | 小型风机叶片检测 | — | [Kaggle](https://www.kaggle.com/datasets/mohammadshekaramiz/small-wind-turbine-blade-dataset-cai-swtb) | 下载脚本 |
| 工业缺陷检测 | NEU-DET | 1,800 张 | 6 类 | — | 热轧带钢表面缺陷 | VOC XML | [Kaggle](https://www.kaggle.com/datasets/kaustubhdikshit/neu-surface-defect-database) | 下载脚本 |
| 工业缺陷检测 | GC10-DET | 2,300+ 张 | 10 类 | — | 金属表面缺陷检测 | COCO JSON | [Kaggle](https://www.kaggle.com/datasets/alex000kim/gc10det) | 下载脚本 |
| 工业缺陷检测 | FSIDD | 多种产品 | 多类 | — | 工业缺陷小样本学习 | — | [Kaggle](https://www.kaggle.com/datasets/aryashah2k/few-shot-industrial-defect-detection) | 下载脚本 |
| 水下图像 | Aquarium COTS | 638 张 | 7 类 | — | 水下生物检测 | YOLO TXT | [Kaggle](https://www.kaggle.com/datasets/slavkoprytula/aquarium-data-cots) | 下载脚本 |
| 水下图像 | Brackish | 14,518 张 | 6 类 | — | 水下目标检测 | COCO JSON | [Kaggle](https://www.kaggle.com/datasets/aalborguniversity/brackish-dataset) | 下载脚本 |
| 水下图像 | URPC2020 | 4,758 张 | 4 类 | — | 水下机器人竞赛 | COCO JSON | [Kaggle](https://www.kaggle.com/datasets/lywang777/urpc2020) | 下载脚本 |
| 遥感图像 | RSOD | 976 张 | 4 类 | — | 遥感小目标检测 | VOC XML | [Kaggle](https://www.kaggle.com/datasets/hoseinyousefiya/rsod-dataset-original) | 下载脚本 |
| 遥感图像 | VisDrone | 10,209 张 | 10 类 | ~540,000 | 无人机密集小目标基准 | COCO JSON | [Kaggle](https://www.kaggle.com/datasets/banuprasadb/visdrone-dataset) | 下载脚本 |
| 遥感图像 | DOTA-v1.5 | 2,806 张 | 16 类 | ~188,000 | 遥感旋转框检测 | DOTA TXT | [Kaggle](https://www.kaggle.com/datasets/pengxiaozhou/dota-v15) | 下载脚本 |

## 按分类明细

### 农业作物 (1.2 GB)

| 数据集 | 描述 | 标注格式 | YOLO兼容 |
|--------|------|---------|---------|
| GWHD 2021 | 全球小麦麦穗检测, 11国, 6,512张 | CSV → 可转YOLO | 需转换 |

### 电网巡检 (12 GB)

| 数据集 | 描述 | 标注格式 | YOLO兼容 |
|--------|------|---------|---------|
| FOTL_Drone | 输电线路6类异物, YOLOv8_BiFPN代码 | YOLO TXT | 直接可用 |
| InsPLAD | 10,607张, 17类, 绝缘子检测/分类/异常 | VOC/COCO | 需转换 |
| MPID | 多类绝缘子合并 | YOLO | 直接可用 |
| STN_PLAD | 输电塔/电力线多尺度 | YOLO | 直接可用 |
| TLID | 712张绝缘子缺陷(损伤/脱落) | VOC | 需转换 |
| TTPLA | 1,243张输电塔/线, 像素级标注 | JSON | 需转换 |

### 绝缘子检测 (782 MB)

| 数据集 | 描述 | 标注格式 | YOLO兼容 |
|--------|------|---------|---------|
| CPLID | 600正常 + 248缺陷(合成)绝缘子 | VOC XML | 需转换 |

### 通用目标检测 (3.8 GB)

| 数据集 | 描述 | 标注格式 | YOLO兼容 |
|--------|------|---------|---------|
| PASCAL VOC 2012 | 22,951张, 20类, 分类/检测/分割 | VOC XML | 需转换 |
| MS COCO val2017 | 80类目标检测基准 | COCO JSON | 需转换 |

### 风力发电检测 (2.9 GB + 193 MB)

| 数据集 | 描述 | 标注格式 | YOLO兼容 |
|--------|------|---------|---------|
| DTU | 丹麦技术大学风机叶片无人机巡检 | — | — |
| Blade Delamination | 叶片分层缺陷 | — | — |
| CAI-SWTB | 小型风机叶片检测 | — | — |

### 工业缺陷检测 (~3.5 GB)

| 数据集 | 描述 | 标注格式 | YOLO兼容 |
|--------|------|---------|---------|
| NEU-DET | 1,800张, 6类热轧带钢缺陷 | VOC XML | 需转换 |
| GC10-DET | 2,300+张, 10类金属表面缺陷 | COCO JSON | 需转换 |
| FSIDD | 多种工业产品缺陷, 小样本 | — | — |

### 水下图像 (~2 GB)

| 数据集 | 描述 | 标注格式 | YOLO兼容 |
|--------|------|---------|---------|
| Aquarium COTS | 638张, 7类水生生物 | YOLO TXT | **直接可用** |
| Brackish | 14,518张, 6类水下生物 | COCO JSON | 需转换 |
| URPC2020 | 4,758张, 4类水下目标 | COCO JSON | 需转换 |

### 遥感图像 (~4.6 GB)

| 数据集 | 描述 | 标注格式 | YOLO兼容 |
|--------|------|---------|---------|
| RSOD | 976张, 4类(飞机/操场/立交桥/油罐) | VOC XML | 需转换 |
| VisDrone | 10,209张, 10类, 540K框, 无人机小目标基准 | COCO JSON | 需转换 |
| DOTA-v1.5 | 2,806张, 16类, 188K框, 旋转框 | DOTA TXT | 需转换 |

## 使用说明

### 快速开始

```bash
# 1. 克隆仓库
git clone git@github.com:malekgwzvsi-netizen/Small-Object-Detection-Dataset.git
cd Small-Object-Detection-Dataset

# 2. 安装依赖
pip install -r download_scripts/requirements.txt

# 3. 配置 Kaggle API (需要 Kaggle 账号)
export KAGGLE_USERNAME="your_username"
export KAGGLE_KEY="your_api_key"

# 4. 预览所有待下载数据集
python download_scripts/download_all.py --dry-run

# 5. 下载全部数据集
python download_scripts/download_all.py

# 6. 或按分类下载
python download_scripts/download_all.py --category 遥感图像
```

### 标注格式转换

```bash
# COCO → YOLO
python download_scripts/coco2yolo.py --coco_json annotations.json --output_dir labels/

# VOC → YOLO
python download_scripts/voc2yolo.py --xml_dir annotations/ --output_dir labels/ --classes classes.txt
```

### 注意事项

- 图片/视频/压缩包/模型权重等大文件在 `.gitignore` 中排除，不占用仓库空间
- 仓库仅包含代码脚本、标注文件、配置文件、文档等元数据 (~6 MB)
- 数据集需通过下载脚本按需获取，下载后的数据保存在本地 `data/` 目录
- 所有下载的数据集会自动打包为 `[场景]_[数据集简写]_Dataset.zip` 格式
