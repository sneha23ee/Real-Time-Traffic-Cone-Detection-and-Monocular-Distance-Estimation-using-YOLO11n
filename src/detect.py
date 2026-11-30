import argparse
import cv2
from ultralytics import YOLO
from distance_estimation import estimate_distance

parser = argparse.ArgumentParser()
parser.add_argument("--source", required=True)
parser.add_argument("--model", default="models/best.pt")
args = parser.parse_args()

source = int(args.source) if args.source.isdigit() else args.source

model = YOLO(args.model)
cap = cv2.VideoCapture(source)

if not cap.isOpened():
    raise SystemExit("Could not open image, video or camera")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model.predict(frame, imgsz=320, conf=0.35, verbose=False)

    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
            height = y2 - y1
            distance = estimate_distance(height, frame.shape[1])

            confidence = float(box.conf[0])
            label = f"Cone {confidence:.2f}"

            if distance is not None:
                label += f" | Approx {distance} m"

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, label, (x1, max(25, y1 - 10)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 0), 2)

    cv2.imshow("Cone Detection and Distance Estimation", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
