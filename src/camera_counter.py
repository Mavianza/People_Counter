import cv2
import time
import statistics
from ultralytics import YOLO

# =====================
# CONFIG
# =====================
SAMPLING_DURATION = 20  # detik
STD_THRESHOLD = 3
RFID_COUNT = 2  # <-- nanti dari sistem RFID
CONFIDENCE = 0.4

# =====================
# LOAD MODEL
# =====================
model = YOLO("yolov8n.pt")  # ringan, cocok laptop

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise RuntimeError("Camera not available")

counts = []
start_time = time.time()

print("[INFO] Sampling started...")

while True:
    ret, frame = cap.read()
    if not ret:
        print("[WARN] Frame read failed")
        break

    results = model(frame, conf=CONFIDENCE, classes=[0], verbose=False)
    count = len(results[0].boxes)
    counts.append(count)

    cv2.putText(frame, f"Live count: {count}", (20,40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    elapsed = int(time.time() - start_time)
    cv2.putText(frame, f"Time: {elapsed}s", (20,80),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,0), 2)

    cv2.imshow("People Counter", frame)

    if cv2.waitKey(1) & 0xFF in [ord('q'), 27]:
        print("[INFO] Exit by user")
        break

    if elapsed >= SAMPLING_DURATION:
        print("[INFO] Sampling finished")
        break

# =====================
# CLEANUP
# =====================
cap.release()
cv2.destroyAllWindows()

# =====================
# ANALYSIS
# =====================
if len(counts) < 5:
    print("STATUS: INVALID (too few frames)")
    exit()

final_count = statistics.mode(counts)
std_dev = statistics.pstdev(counts)
diff = abs(final_count - RFID_COUNT)

print("\n===== RESULT =====")
print(f"Camera Count : {final_count}")
print(f"RFID Count   : {RFID_COUNT}")
print(f"Std Dev      : {std_dev:.2f}")
print(f"Difference   : {diff}")

if std_dev > STD_THRESHOLD:
    print("STATUS: INVALID (unstable detection)")
elif diff >= 3:
    print("STATUS: ANOMALY (possible cheating)")
else:
    print("STATUS: VALID")
