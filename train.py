"""
YOLOv8 安全帽检测 - 训练脚本（GTX 1060 6GB 优化）
用法: python train.py
"""
from ultralytics import YOLO
import torch


def main():
    device = 0 if torch.cuda.is_available() else "cpu"
    print(f"使用设备: {'GPU - ' + torch.cuda.get_device_name(0) if device == 0 else 'CPU'}")

    model = YOLO("yolov8n.pt")

    results = model.train(
        data="data/hard-hat-workers/data.yaml",
        epochs=50,
        imgsz=640,
        batch=16,
        device=device,
        project="runs",
        name="helmet",
        patience=10,
        workers=4,
        save=True,
    )

    print(f"\n训练完成！结果保存在: {results.save_dir}")
    print(f"最佳权重: {results.save_dir}/weights/best.pt")


if __name__ == '__main__':
    main()
