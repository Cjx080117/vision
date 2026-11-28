import cv2
from pathlib import Path

root = Path(__file__).resolve().parents[1]
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
if not cap.isOpened():
    raise SystemExit("无法打开摄像头，请检查权限和占用。")
try:
    while True:
        ok, frame = cap.read()
        if not ok:
            print("无法读取摄像头画面")
            break
        cv2.imshow("Camera - S: save, Q: quit", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("s"):
            target = root / "data/photo.jpg"
            if not cv2.imwrite(str(target), frame):
                print("照片保存失败")
            else:
                print(f"照片已保存: {target}")
            break
        if key == ord("q"):
            break
finally:
    cap.release()
    cv2.destroyAllWindows()
