"""
YOLOv8 安全帽检测 - 推理脚本
用法:
  python detect.py --source images/test.jpg        # 检测单张图片
  python detect.py --source images/                # 检测整个文件夹
  python detect.py --source 0                      # 实时摄像头
"""
import argparse
from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="images/", help="图片路径、文件夹或摄像头编号")
    parser.add_argument("--weights", default="runs/helmet/weights/best.pt", help="模型权重路径")
    parser.add_argument("--conf", type=float, default=0.4, help="置信度阈值")
    args = parser.parse_args()

    model = YOLO(args.weights)
    results = model.predict(source=args.source, conf=args.conf, save=True, project="runs", name="detect")

    print(f"\n检测完成！结果保存在: runs/detect/")


if __name__ == '__main__':
    main()
