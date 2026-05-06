# 图像复原科研项目 — 数据集汇总

本目录包含用于图像复原和目标检测研究的数据集，涵盖电力巡检、农业生产、风力发电等多个领域。

---

## 数据集总览

| 类别 | 目录 | 大小 | 内容 |
|------|------|------|------|
| 农业作物 | `农业作物/` | 1.2 GB | 全球小麦麦穗检测数据集 (GWHD 2021) |
| 电网巡检 | `电网巡检（输电塔、绝缘子、电力线综合）/` | 12 GB | 6个输电线路/绝缘子/电力线检测数据集 |
| 绝缘子检测 | `绝缘子检测/` | 782 MB | CPLID 中国电力线路绝缘子数据集 |
| 通用目标检测 | `通用目标检测/` | 3.8 GB | PASCAL VOC 2012 + MS COCO (部分) |
| 风力发电检测 | `风力发电检测/` | 2.9 GB | DTU + CAI-SWTB + Blade Delamination |
| 工业缺陷检测 | `工业缺陷检测/` | 0 GB (待下载) | NEU-DET + GC10-DET + FSIDD |
| 水下图像 | `水下图像/` | 0 GB (待下载) | Aquarium + Brackish + URPC2020 |
| 遥感图像 | `遥感图像/` | 0 GB (待下载) | RSOD + VisDrone + DOTA |

> 注：新分类的数据集通过 Kaggle 下载脚本按需获取，不直接存储在仓库中。


---

## 快速开始

```bash
# 1. 安装依赖
pip install -r download_scripts/requirements.txt

# 2. 配置 Kaggle API
export KAGGLE_USERNAME="your_username"
export KAGGLE_KEY="your_api_key"

# 3. 下载全部数据集
python download_scripts/download_all.py

# 4. 或按分类下载
python download_scripts/download_all.py --category 遥感图像
```

完整数据集清单见 [DATASET_SUMMARY.md](DATASET_SUMMARY.md)。

---

## 详细说明

### 农业作物 (1.2 GB)

Global Wheat Head Detection (GWHD) 2021 — 小麦麦穗检测国际基准数据集。6,512张图像 (1024x1024), 275,000+ 标注框, 11国数据。

### 电网巡检 (12 GB)

包含6个数据集：
- **FOTL_Drone** (22 MB) — YOLOv8_BiFPN 代码库, 输电线路6类异物检测
- **InsPLAD** (6.0 GB) — 绝缘子综合数据集, 10,607张图像, 17类, 检测/分类/异常检测
- **MPID** — 多类绝缘子合并检测数据集 (YOLOv7格式)
- **STN_PLAD** (944 MB) — 输电塔/电力线多尺度目标检测
- **TLID** (611 KB) — 绝缘子缺陷检测 (712张, 损伤/脱落)
- **TTPLA** (4.3 GB) — 输电塔和电力线检测与分割 (1,243张, 像素级标注)

### 绝缘子检测 (782 MB)

CPLID — 中国电力线路绝缘子数据集：600张正常 + 248张缺陷(合成)绝缘子图像, VOC格式标注。

### 通用目标检测 (3.8 GB)

- **PASCAL VOC 2012** — 22,951张图像, 20类, 分类/检测/分割基准
- **MS COCO** — 80类目标检测基准 (验证集待下载完成)

### 风力发电检测 (2.9 GB)

DTU — 丹麦技术大学风力发电机叶片无人机巡检数据集, 用于叶片表面缺陷检测。

---

## 使用说明

- 大部分图片数据已压缩为 `.zip` 格式以节省磁盘空间
- 使用前请解压对应的 zip 文件
- 每个子目录包含详细的 `README.md` 说明
- 标注格式: VOC XML / COCO JSON / YOLO TXT 等
- 完整数据集清单与下载说明见 [DATASET_SUMMARY.md](DATASET_SUMMARY.md)

## 复现流程

1. 克隆本仓库（仅 ~6 MB 元数据）
2. 安装 `pip install -r download_scripts/requirements.txt`
3. 配置 Kaggle API 凭证
4. 运行 `python download_scripts/download_all.py` 下载全部数据
5. 需要 YOLO 格式时运行 `python download_scripts/coco2yolo.py` 或 `voc2yolo.py` 转换
6. 下载后数据保存在各分类的 `data/` 子目录中（不入 Git）

## 目录结构

```
Dataset/
├── README.md
├── CLAUDE.md
│
├── 农业作物/                        (1.2 GB)
│   ├── README.md
│   ├── 全球小麦.txt
│   └── data/                        (GWHD 2021 - Arrow格式)
│
├── 电网巡检（输电塔、绝缘子、电力线综合）/  (12 GB)
│   ├── README.md
│   ├── FOTL_Drone/                  (YOLOv8_BiFPN 代码)
│   ├── InsPLAD/                     (绝缘子综合数据集 zips)
│   ├── InsPLAD-paper/               (论文仓库)
│   ├── MPID/                        (多类绝缘子说明)
│   ├── STN_PLAD/                    (输电塔/电力线 zip)
│   ├── TLID/                        (绝缘子缺陷说明)
│   └── TTPLA/                       (输电塔/电力线 zip + 脚本)
│
├── 绝缘子检测/                       (782 MB)
│   ├── README.md
│   ├── CPLID/                       (InsulatorDataSet 标注和缩略图zips)
│   └── InsulatorDataSet-master.zip  (原始完整包)
│
├── 通用目标检测/                      (3.8 GB)
│   ├── README.md
│   ├── COCO/                        (val2017 未完成)
│   └── VOC/                         (PASCAL VOC 2012)
│
└── 风力发电检测/                      (2.9 GB)
    ├── README.md
    └── DTU/                         (DTU风机叶片数据集 zip)

├── 工业缺陷检测/                      (待下载)
│   ├── README.md
│   └── download_scripts/
│       ├── download_neu_det.py
│       ├── download_gc10det.py
│       └── download_fsidd.py

├── 水下图像/                          (待下载)
│   ├── README.md
│   └── download_scripts/
│       ├── download_aquarium.py
│       ├── download_brackish.py
│       └── download_urpc2020.py

└── 遥感图像/                          (待下载)
    ├── README.md
    └── download_scripts/
        ├── download_rsod.py
        ├── download_visdrone.py
        └── download_dota.py
```
