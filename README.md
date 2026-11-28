# Vision：图像处理与相机标定

环境：Windows，Python 3.14，uv 虚拟环境；依赖 NumPy、opencv-python。使用 VS Code 或兼容编辑器打开本项目时，项目设置指定 `.venv/Scripts/python.exe`；如未自动选中，在编辑器的 Python 解释器选择器中选择该路径。安装 uv 的官方方法见 https://docs.astral.sh/uv/getting-started/installation/，安装后重新打开终端。

```powershell
uv venv --python 3.14
uv pip install -r requirements.txt
.\.venv\Scripts\python.exe src/capture.py
.\.venv\Scripts\python.exe src/process.py
.\.venv\Scripts\python.exe src/calibrate.py
```

## 拍照
运行拍照程序，在窗口按 S 保存、Q 退出。原图：

![原图](data/photo.jpg)

## 数组与通道操作
原图 shape 为 `(480, 640, 3)`，dtype 为 `uint8`，高 480、宽 640、3 通道；坐标 `(u, v)=(320, 240)` 的 BGR 值为 `[228, 225, 220]`。裁剪范围 x=[160,480)、y=[120,360)，红色区域 x=[80,160)、y=[60,120)，左闭右开。彩色图形状为 `(480,640,3)`，灰度图为 `(480,640)`。OpenCV 彩色通道顺序为 **BGR**。

![裁剪](results/crop.jpg)
![通道对比](results/channels.jpg)

## 滤波
固定随机种子 42，选取 5% 像素加入椒盐噪声，分别使用 3×3 和 9×9 中值滤波。9×9 的噪点去除更强，但边缘更模糊、细节和纹理损失更多。

![滤波对比](results/filter.jpg)
![局部放大](results/filter_detail.jpg)

## 相机标定
OpenCV 官方 left 棋盘图片，内角点为 9 列 × 6 行；12/12 张检测成功，图片分辨率 640×480，RMS 重投影误差为 **0.421580 像素**。

内参矩阵：
```
[[535.71305452, 0, 342.65909746],
 [0, 535.58698581, 235.66323868],
 [0, 0, 1]]
```
畸变系数：`[-0.261223761, -0.0694230472, 0.00185760949, -0.000145069030, 0.284678523]`。

fx、fy 是以像素为单位的水平和垂直焦距；cx、cy 是主点的像素坐标。这些参数属于棋盘数据集的相机，不适用于本机摄像头的准确校正。相邻角点距离设为 1 棋盘单位。

![角点1](results/corners_1.jpg)
![角点2](results/corners_2.jpg)
![角点3](results/corners_3.jpg)

左侧原图，右侧去畸变：
![去畸变](results/undistort.jpg)

棋盘图片来源：[OpenCV samples/data](https://github.com/opencv/opencv/tree/4.x/samples/data)。

