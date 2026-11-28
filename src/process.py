from pathlib import Path
import cv2
import numpy as np

root = Path(__file__).resolve().parents[1]
out = root / "results"
out.mkdir(exist_ok=True)


def save(name, img):
    if not cv2.imwrite(str(out / name), img):
        raise RuntimeError(f"保存失败: {name}")


def panel(images, labels, width=480):
    rows = []
    for image, label in zip(images, labels):
        if image.ndim == 2:
            image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
        h, w = image.shape[:2]
        image = cv2.resize(image, (width, round(h * width / w)))
        image = cv2.copyMakeBorder(
            image, 35, 0, 0, 0, cv2.BORDER_CONSTANT, value=(255, 255, 255)
        )
        cv2.putText(image, label, (8, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 0, 0), 2)
        rows.append(image)
    return cv2.hconcat(rows)


img = cv2.imread(str(root / "data/photo.jpg"))
if img is None:
    raise SystemExit("缺少 data/photo.jpg，请先运行 capture.py")
h, w, c = img.shape
u, v = w // 2, h // 2
print(
    f"shape={img.shape}, dtype={img.dtype}; 高={h}, 宽={w}, 通道={c}; 像素 ({u}, {v}) BGR={img[v, u]}"
)
x1, x2 = w // 4, 3 * w // 4
y1, y2 = h // 4, 3 * h // 4
save("crop.jpg", img[y1:y2, x1:x2])
red = img.copy()
red[h // 8 : h // 4, w // 8 : w // 4] = (0, 0, 255)
channels = []
for i in range(3):
    a = np.zeros_like(img)
    a[:, :, i] = img[:, :, i]
    channels.append(a)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
print(
    f"灰度图 shape={gray.shape}，彩色图 shape={img.shape}；裁剪 x=[{x1},{x2}), y=[{y1},{y2})；红块 x=[{w // 8},{w // 4}), y=[{h // 8},{h // 4})"
)
save(
    "channels.jpg",
    panel(
        [img, red, *channels, gray],
        ["Original", "Red region", "Blue", "Green", "Red", "Gray"],
    ),
)
rng = np.random.default_rng(42)
noisy = gray.copy()
indexes = rng.choice(h * w, size=int(h * w * 0.05), replace=False)
vals = rng.integers(0, 2, size=len(indexes), dtype=np.uint8) * 255
noisy.flat[indexes] = vals
m3 = cv2.medianBlur(noisy, 3)
m9 = cv2.medianBlur(noisy, 9)
save(
    "filter.jpg",
    panel([gray, noisy, m3, m9], ["Gray", "5% noise", "Median 3x3", "Median 9x9"]),
)
save(
    "filter_detail.jpg",
    panel(
        [a[y1:y2, x1:x2] for a in [gray, noisy, m3, m9]],
        ["Gray detail", "Noise detail", "3x3 detail", "9x9 detail"],
    ),
)
