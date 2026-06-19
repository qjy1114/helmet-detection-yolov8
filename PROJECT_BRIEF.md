# 项目交接说明 — 安全帽检测（YOLOv8）

## 背景

本项目是用户为投递以下岗位准备的 GitHub 作品集项目：

**目标公司**：中科非凡机器人（杭州）有限公司  
**目标岗位**：AI算法助理实习（2026年暑期）  
**招聘要求关键词**：Python、YOLOv8目标检测、数据集标注与清洗、模型训练与调优、边缘设备部署（K230/Jetson）、Linux使用经验  

**项目目的**：做出一个真实可运行的 YOLOv8 目标检测项目，训练完成后截图结果放入 README，上传 GitHub 供面试官查看。

---

## 当前电脑环境

- GPU：NVIDIA GTX 1060（6GB VRAM）→ 支持 CUDA 训练
- 操作系统：Windows

---

## 你需要帮用户完成的事情

### 第一步：环境准备

1. 确认 CUDA 是否可用：
```bash
python -c "import torch; print(torch.cuda.is_available(), torch.cuda.get_device_name(0))"
```
如果输出 `True`，说明 GPU 可用，继续下一步。  
如果输出 `False`，需要安装对应 CUDA 版本的 PyTorch：访问 https://pytorch.org/get-started/locally/ 选择对应版本安装。

2. 安装依赖：
```bash
pip install -r requirements.txt
```

---

### 第二步：下载数据集

数据集来自 Roboflow Universe（Hard Hat Workers，公开免费数据集，约5000张标注图片，类别：helmet/head/person）。

**已完成**：用户已注册 Roboflow 账号并把 Private API Key 存入 `api_key.txt`（该文件已被 .gitignore 排除，不会上传 GitHub）。

**直接运行**：
```bash
python download_data.py
```

`download_data.py` 会自动从 `api_key.txt` 读取 Key 并下载数据集。

**如果下载失败（提示 404 / 找不到数据集）**：脚本里写死的 `joseph-nelson/hard-hat-workers` version 12 可能已变更。请到 https://universe.roboflow.com 搜索 "hard hat" 或 "safety helmet"，打开任一数据集 → Download Dataset → 选 YOLOv8 格式 → "show download code"，把代码里的 workspace / project / version 替换到 `download_data.py` 对应三行。

**如果国内网络访问 Roboflow 不稳定**：可改用国内数据集 SHWD（Safety Helmet Wearing Dataset），在魔搭社区 ModelScope、百度飞桨 AI Studio、Gitee 上有镜像。下载后转成 YOLO 格式放入 `data/` 即可，记得相应修改 `train.py` 里的 `data=` 路径指向新的 `data.yaml`。

下载完成后，`data/hard-hat-workers/` 目录下会有 `data.yaml`、`train/`、`valid/`、`test/` 文件夹。

---

### 第三步：训练模型

```bash
python train.py
```

预计训练时间（GTX 1060）：**30~60 分钟**（50 epochs）  
训练结束后，结果保存在 `runs/helmet/`，包含：
- `weights/best.pt`：最佳模型权重
- `results.png`：训练曲线（loss、mAP等）
- 混淆矩阵、PR曲线等评估图

---

### 第四步：推理检测

训练完成后，用模型检测测试图片：

```bash
python detect.py --source data/hard-hat-workers/test/images/
```

检测结果图保存在 `runs/detect/` 目录，图片上会框出人员并标注是否佩戴安全帽。

---

### 第五步：更新 README（重要！）

训练完成后，需要将实际结果填入 `README.md`：

1. 将 `runs/helmet/results.png`（训练曲线）截图或复制到项目根目录，重命名为 `results.png`
2. 从 `runs/detect/` 中选 2~3 张好看的检测结果图，放入项目根目录（如 `demo1.jpg`、`demo2.jpg`）
3. 更新 README.md 中的"效果展示"部分，添加图片引用：
   ```markdown
   ![检测效果](demo1.jpg)
   ![训练曲线](results.png)
   ```
4. 将训练指标填入 README 表格（mAP、Precision、Recall数值从 `runs/helmet/results.csv` 最后一行获取）

---

### 第六步：上传 GitHub

用户已有 GitHub 账号（用户名：qjy1114），需要为这个项目创建新仓库并推送：

1. 在 GitHub 创建新仓库（建议名称：`helmet-detection-yolov8`）
2. 在项目目录运行：
```bash
git init
git add .
git commit -m "YOLOv8 helmet detection project"
git branch -M main
git remote add origin https://github.com/qjy1114/helmet-detection-yolov8.git
git push -u origin main
```
注意：`data/`、`runs/`、`*.pt` 已在 `.gitignore` 中排除（文件太大不上传），但截图结果图片需要手动 `git add` 后提交。

---

## 项目文件说明

| 文件 | 作用 |
|------|------|
| `train.py` | 训练脚本，已配置好 GTX 1060 参数（batch=16, imgsz=640, epochs=50） |
| `detect.py` | 推理脚本，支持图片/文件夹/摄像头 |
| `download_data.py` | Roboflow 数据集下载脚本 |
| `requirements.txt` | 依赖列表 |
| `README.md` | 项目说明（训练后需补充结果截图和指标） |
| `.gitignore` | 排除大文件（data/、runs/、*.pt） |

---

## 与招聘要求的对应关系

| 招聘要求 | 本项目体现 |
|----------|------------|
| 熟悉 Python | 全部代码 Python 实现 |
| 了解目标检测（YOLO） | YOLOv8 训练+推理 |
| 数据集标注与清洗 | 使用标注好的数据集，download_data.py 处理下载 |
| 模型训练与调优 | train.py，50 epochs，含早停 |
| Linux 使用经验 | 可在 README 中补充说明在 Linux 下也可运行 |
| 边缘设备部署 | （可选加分项）将 best.pt 导出为 ONNX 格式，说明可部署到 Jetson/K230 |

---

## 可选加分项（如有余力）

训练完成后，可以把模型导出为 ONNX 格式（边缘设备部署常用格式），增加一个导出脚本：

```python
from ultralytics import YOLO
model = YOLO("runs/helmet/weights/best.pt")
model.export(format="onnx")
```

在 README 中说明"模型已导出为 ONNX 格式，可部署至 Jetson Nano / K230 等边缘设备"，直接命中 AI算法助理岗位的"边缘设备部署"要求。
