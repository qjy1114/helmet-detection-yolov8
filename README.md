# 安全帽佩戴检测 | Helmet Detection (YOLOv8)

基于 YOLOv8 的施工现场安全帽佩戴检测系统，自动识别人员是否正确佩戴安全帽（适用于 Jetson Nano / K230 等边缘设备部署）。

## 效果展示

![检测效果](demo/detection_results.jpg)

*在实际测试集上的检测效果：绿色框 = helmet（已佩戴安全帽），红色框 = head（未佩戴安全帽）*

## 技术栈

- **YOLOv8n**（Ultralytics）— 目标检测模型（300万参数，8.1 GFLOPs）
- **PyTorch 2.5.1 + CUDA 12.4** — NVIDIA RTX 4060 8GB 训练
- **数据集**：Hard Hat Workers Dataset（Roboflow，~5000张标注图片）
- **类别**：`head`（未戴安全帽）、`helmet`（已佩戴安全帽）

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 下载数据集

在 [roboflow.com](https://app.roboflow.com) 注册免费账号，获取 API Key 后创建 `api_key.txt`：

```bash
python download_data.py
```

### 3. 训练模型

```bash
python train.py
```

YOLOv8n 训练 50 epochs（early stopping patience=10），RTX 4060 约需 1.5 小时。训练完成后在 `runs/helmet/` 查看权重和结果。

### 4. 推理检测

```bash
# 检测单张图片
python detect.py --source images/test.jpg

# 检测整个文件夹
python detect.py --source images/

# 实时摄像头检测
python detect.py --source 0
```

### 5. 导出 ONNX（边缘部署）

```bash
python export_onnx.py
```

导出 ONNX 模型后可直接部署到 Jetson Nano、K230 等边缘计算设备。

## 训练结果

| 指标 | 数值 |
|------|------|
| mAP@0.5 | 0.969 |
| mAP@0.5:0.95 | 0.649 |
| Precision | 0.944 |
| Recall | 0.927 |
| 最佳轮次 | Epoch 31/50 |
| 训练时间 | ~90分钟（RTX 4060） |

![训练曲线](demo/training_curves.png)

## 项目结构

```
├── train.py           # 训练脚本
├── detect.py          # 推理脚本
├── export_onnx.py     # ONNX 导出（边缘部署）
├── download_data.py   # 数据集下载
├── requirements.txt
├── runs/helmet/       # 训练输出（best.pt / best.onnx）
└── data/              # 数据集
```
