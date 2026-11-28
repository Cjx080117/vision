# 图像处理与相机标定

用摄像头拍一张照片，练习 NumPy 数组操作、OpenCV 滤波和棋盘格相机标定。

## 环境和运行

- Windows，Python 3.14
- 用 uv 创建虚拟环境，安装 NumPy 和 OpenCV
- 编辑器中选择 `.venv/Scripts/python.exe` 作为 Python 解释器

[uv 安装说明](https://docs.astral.sh/uv/getting-started/installation/)。安装后重新打开终端，在项目目录下运行：

```powershell
uv venv --python 3.14
uv pip install -r requirements.txt
.\.venv\Scripts\python.exe src/capture.py
.\.venv\Scripts\python.exe src/process.py
.\.venv\Scripts\python.exe src/calibrate.py
```

## 拍照

运行 `capture.py` 后，按 S 保存照片，按 Q 退出。

![原图](data/photo.jpg)

## 数组和通道

原图的 shape 是 `(480, 640, 3)`，dtype 是 `uint8`：高 480、宽 640，共 3 个通道。选取的像素坐标是 `(u, v) = (320, 240)`，对应的值是 `[228, 225, 220]`。转为灰度后，shape 变成 `(480, 640)`。

**简答：OpenCV 彩色图像的三个通道按什么顺序排列？**

答：按 B、G、R 顺序排列，即蓝、绿、红。

裁剪区域为 x=[160, 480)、y=[120, 360)，改成红色的区域为 x=[80, 160)、y=[60, 120)，坐标范围均为左闭右开。

![裁剪结果](results/crop.jpg)
![原图、局部改色、BGR 单通道和灰度对比](results/channels.jpg)

## 滤波

在灰度图中随机选取 5% 的像素加入椒盐噪声，随机种子为 42。下图分别是灰度图、含噪图、3×3 和 9×9 中值滤波结果。

![滤波对比](results/filter.jpg)
![相同区域放大对比](results/filter_detail.jpg)

**简答：滤波核从 3×3 增大到 9×9 后，图像有什么变化？**

答：从局部图可以看到，9×9 核去除噪点更明显，但边缘也更模糊，一些纹理细节被抹掉了。

## 相机标定

使用 [OpenCV 官方 left 棋盘图](https://github.com/opencv/opencv/tree/4.x/samples/data)，棋盘内角点为 9 列、6 行。12 张图片全部检测成功，图片分辨率为 640×480，相邻角点距离设为 1 个棋盘单位。

RMS 重投影误差：**0.421580 像素**。

内参矩阵：

```text
[[535.71305452,   0,          342.65909746],
 [  0,          535.58698581, 235.66323868],
 [  0,            0,            1          ]]
```

畸变系数：`[-0.261223761, -0.0694230472, 0.00185760949, -0.000145069030, 0.284678523]`。

**简答：内参矩阵中的 fx、fy、cx、cy 分别表示什么？**

答：fx、fy 分别是以像素为单位的水平和垂直焦距；cx、cy 分别是主点的水平和垂直像素坐标。

这些参数对应的是数据集的相机，不能直接用来准确校正电脑摄像头。

角点检测结果：

![角点 1](results/corners_1.jpg)
![角点 2](results/corners_2.jpg)
![角点 3](results/corners_3.jpg)

去畸变对比，左边是原图，右边是处理后的图：

![去畸变对比](results/undistort.jpg)

