import time
import glob
from ultralytics import YOLO

model = YOLO("models/best.pt")

images = glob.glob("dataset/images/test/*")
if not images:
    raise SystemExit("No test images found")

image = images[0]

for _ in range(5):
    model.predict(image, imgsz=320, verbose=False)

iterations = 30
start = time.perf_counter()

for _ in range(iterations):
    model.predict(image, imgsz=320, verbose=False)

elapsed = time.perf_counter() - start
avg_ms = elapsed * 1000 / iterations
fps = 1000 / avg_ms

print("Device: CPU")
print("Iterations:", iterations)
print("Average inference time:", round(avg_ms, 2), "ms")
print("Approximate FPS:", round(fps, 2))
