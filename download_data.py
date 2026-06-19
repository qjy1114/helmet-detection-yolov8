"""
下载安全帽检测数据集（Roboflow 公开数据集）

使用前：
1. 访问 https://app.roboflow.com 注册免费账号（Public Plan）
2. 进入 https://app.roboflow.com/settings/api 复制 Private API Key
3. 把 Key 写入同目录下的 api_key.txt 文件（单独一行）

然后运行: python download_data.py
"""

from pathlib import Path
from roboflow import Roboflow

# 从 api_key.txt 读取 API Key（该文件已在 .gitignore 中，不会上传 GitHub）
key_file = Path(__file__).with_name("api_key.txt")
if not key_file.exists():
    raise SystemExit("缺少 api_key.txt，请把 Roboflow Private API Key 写入该文件后重试。")
API_KEY = key_file.read_text(encoding="utf-8").strip()

rf = Roboflow(api_key=API_KEY)

# 安全帽检测数据集（Hard Hat Workers）
# 注意：如果下面这个 workspace/project/version 下载失败（提示 404 或找不到），
#       请到 https://universe.roboflow.com 搜索 "hard hat" 或 "safety helmet"，
#       打开任意一个数据集 -> 点 Download Dataset -> 选 YOLOv8 格式 ->
#       选 "show download code"，把弹出代码里的 workspace / project / version 替换到下面三行。
project = rf.workspace("joseph-nelson").project("hard-hat-workers")
version = project.version(12)
dataset = version.download("yolov8", location="data/hard-hat-workers")

print("\n数据集下载完成！路径：data/hard-hat-workers")
print("接下来运行：python train.py")
