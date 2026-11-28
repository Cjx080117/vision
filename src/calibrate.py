from pathlib import Path
import cv2
import numpy as np

root = Path(__file__).resolve().parents[1]
out = root / "results"
out.mkdir(exist_ok=True)
pattern = (9, 6)
obj = np.zeros((pattern[0] * pattern[1], 3), np.float32)
obj[:, :2] = np.mgrid[0 : pattern[0], 0 : pattern[1]].T.reshape(-1, 2)
objects = []
points = []
size = None
first = None
files = sorted((root / "data/calibration").glob("left*.jpg"))
for path in files:
    img = cv2.imread(str(path))
    if img is None:
        continue
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    current = (gray.shape[1], gray.shape[0])
    if size is not None and current != size:
        print("尺寸不同，跳过", path.name)
        continue
    found, corners = cv2.findChessboardCorners(gray, pattern)
    if not found:
        print("未检测到", path.name)
        continue
    size = current
    corners = cv2.cornerSubPix(
        gray,
        corners,
        (11, 11),
        (-1, -1),
        (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001),
    )
    objects.append(obj.copy())
    points.append(corners)
    if first is None:
        first = img.copy()
    if len(objects) <= 3:
        cv2.imwrite(
            str(out / f"corners_{len(objects)}.jpg"),
            cv2.drawChessboardCorners(img.copy(), pattern, corners, found),
        )
if len(objects) < 3:
    raise SystemExit(f"仅 {len(objects)} 张成功，标定需要至少三张")
rms, K, dist, _, _ = cv2.calibrateCamera(objects, points, size, None, None)
np.savez(
    out / "camera_params.npz",
    camera_matrix=K,
    dist_coeffs=dist,
    image_size=np.array(size),
)
und = cv2.undistort(first, K, dist)
cv2.imwrite(str(out / "undistort.jpg"), cv2.hconcat([first, und]))
report = f"检测成功 {len(objects)}/{len(files)} 张，内角点 {pattern}，分辨率 {size}\nRMS: {rms:.6f} pixels\nK:\n{K}\ndistortion:\n{dist}\n"
print(report)
(out / "calibration.txt").write_text(report, encoding="utf-8")
