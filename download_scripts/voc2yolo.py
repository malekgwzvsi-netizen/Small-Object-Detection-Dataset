#!/usr/bin/env python3
"""
PASCAL VOC XML 标注格式转 YOLO TXT 格式转换工具

用法:
    python voc2yolo.py --xml_dir annotations/ --output_dir labels/ --classes classes.txt
"""

import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def parse_voc_xml(xml_path):
    """解析单个 VOC XML 文件, 返回标注列表"""
    tree = ET.parse(xml_path)
    root = tree.getroot()

    size = root.find('size')
    width = float(size.find('width').text)
    height = float(size.find('height').text)

    objects = []
    for obj in root.findall('object'):
        name = obj.find('name').text
        bndbox = obj.find('bndbox')
        xmin = float(bndbox.find('xmin').text)
        ymin = float(bndbox.find('ymin').text)
        xmax = float(bndbox.find('xmax').text)
        ymax = float(bndbox.find('ymax').text)
        objects.append({
            'name': name,
            'bbox': [xmin, ymin, xmax, ymax],
        })

    return width, height, objects


def voc_to_yolo(xml_dir: str, output_dir: str, classes: list):
    """
    批量转换 VOC XML 到 YOLO TXT

    Args:
        xml_dir: 包含 VOC XML 文件的目录
        output_dir: YOLO TXT 输出目录
        classes: 类别名称列表 (顺序决定 class_id)
    """
    os.makedirs(output_dir, exist_ok=True)
    class_map = {name: i for i, name in enumerate(classes)}

    xml_files = list(Path(xml_dir).glob('*.xml'))
    if not xml_files:
        print(f"错误: {xml_dir} 中未找到 XML 文件")
        return

    stats = {'processed': 0, 'empty': 0, 'unknown_class': set()}

    for xml_path in xml_files:
        width, height, objects = parse_voc_xml(xml_path)
        stem = xml_path.stem
        txt_path = os.path.join(output_dir, f"{stem}.txt")

        lines = []
        for obj in objects:
            if obj['name'] not in class_map:
                stats['unknown_class'].add(obj['name'])
                continue

            xmin, ymin, xmax, ymax = obj['bbox']
            x_center = ((xmin + xmax) / 2) / width
            y_center = ((ymin + ymax) / 2) / height
            norm_w = (xmax - xmin) / width
            norm_h = (ymax - ymin) / height

            lines.append(
                f"{class_map[obj['name']]} {x_center:.6f} {y_center:.6f} {norm_w:.6f} {norm_h:.6f}"
            )

        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines) + '\n' if lines else '')

        if lines:
            stats['processed'] += 1
        else:
            stats['empty'] += 1

    print(f"转换完成: {stats['processed']} 个有标注, {stats['empty']} 个空标注")
    if stats['unknown_class']:
        print(f"未知类别: {stats['unknown_class']}")
    return stats


def main():
    import argparse
    parser = argparse.ArgumentParser(description='VOC XML → YOLO 格式转换')
    parser.add_argument('--xml_dir', required=True, help='VOC XML 目录')
    parser.add_argument('--output_dir', required=True, help='YOLO TXT 输出目录')
    parser.add_argument('--classes', required=True, help='类别列表文件 (每行一个类名)')
    args = parser.parse_args()

    with open(args.classes, 'r', encoding='utf-8') as f:
        classes = [line.strip() for line in f if line.strip()]

    voc_to_yolo(args.xml_dir, args.output_dir, classes)


if __name__ == '__main__':
    main()
