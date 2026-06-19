"""
导出模型为 ONNX 格式（可部署到 Jetson Nano / K230 边缘设备）
用法: python export_onnx.py
"""
from ultralytics import YOLO


def main():
    model = YOLO("runs/helmet/weights/best.pt")
    model.export(format="onnx", imgsz=640, simplify=False, opset=17)
    print("导出完成：runs/helmet/weights/best.onnx")
    print("此模型可部署到 Jetson Nano、K230 等边缘计算设备。")


if __name__ == '__main__':
    main()
