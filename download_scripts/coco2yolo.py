#!/usr/bin/env python3
"""
COCO JSON 标注格式转 YOLO TXT 格式转换工具

用法:
    python coco2yolo.py --coco_json annotations.json --output_dir labels/
    或作为模块导入:
    from download_scripts.coco2yolo import coco_to_yolo
"""

import json
import os
import sys
from pathlib import Path


def coco_to_yolo(coco_json_path: str, output_dir: str):
    """
    将 COCO JSON 标注转换为 YOLO TXT 格式

    Args:
        coco_json_path: COCO 格式 JSON 文件路径
        output_dir: 输出 YOLO TXT 文件的目录
    """
    with open(coco_json_path, 'r', encoding='utf-8') as f:
        coco = json.load(f)

    os.makedirs(output_dir, exist_ok=True)

    # 构建类别映射: COCO category_id -> 0-based class index
    categories = {cat['id']: i for i, cat in enumerate(coco['categories'])}

    # 构建图片信息映射: image_id -> {filename, width, height}
    images = {}
    for img in coco['images']:
        images[img['id']] = {
            'file_name': img['file_name'],
            'width': img['width'],
            'height': img['height'],
        }

    # 按 image_id 分组标注
    annotations_by_image = {}
    for ann in coco['annotations']:
        img_id = ann['image_id']
        if img_id not in annotations_by_image:
            annotations_by_image[img_id] = []
        annotations_by_image[img_id].append(ann)

    # 为每张图片生成 YOLO TXT
    stats = {'processed': 0, 'empty': 0, 'skipped': 0}

    for img_id, img_info in images.items():
        stem = Path(img_info['file_name']).stem
        txt_path = os.path.join(output_dir, f"{stem}.txt")

        anns = annotations_by_image.get(img_id, [])
        lines = []

        for ann in anns:
            cat_id = ann['category_id']
            if cat_id not in categories:
                continue

            bbox = ann['bbox']  # COCO: [x, y, width, height]
            x, y, w, h = bbox

            # 转换为 YOLO 格式 (归一化中心点 + 宽高)
            x_center = (x + w / 2) / img_info['width']
            y_center = (y + h / 2) / img_info['height']
            norm_w = w / img_info['width']
            norm_h = h / img_info['height']

            # 裁剪到 [0, 1]
            x_center = max(0, min(1, x_center))
            y_center = max(0, min(1, y_center))
            norm_w = max(0, min(1, norm_w))
            norm_h = max(0, min(1, norm_h))

            class_idx = categories[cat_id]
            lines.append(f"{class_idx} {x_center:.6f} {y_center:.6f} {norm_w:.6f} {norm_h:.6f}")

        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines) + '\n' if lines else '')

        if lines:
            stats['processed'] += 1
        else:
            stats['empty'] += 1

    print(f"转换完成: {stats['processed']} 个有标注, {stats['empty']} 个空标注")
    return stats


def main():
    import argparse
    parser = argparse.ArgumentParser(description='COCO → YOLO 格式转换')
    parser.add_argument('--coco_json', required=True, help='COCO JSON 文件路径')
    parser.add_argument('--output_dir', required=True, help='YOLO TXT 输出目录')
    args = parser.parse_args()
    coco_to_yolo(args.coco_json, args.output_dir)


if __name__ == '__main__':
    main()
