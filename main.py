# main.py

import cv2
import time
import numpy as np
from detector import PeopleDetector
from tracker import CrowdTracker
from alerts import AlertSystem
from mqtt_client import MQTTPublisher
from dashboard import push_alert
from ultralytics import YOLO

# -----------------------------
# CONFIGURATION
# -----------------------------
CAMERA_URL = 0  # 0 = webcam
CAMERA_ID = "cam_01"
DENSITY_THRESHOLD = 20
SURGE_THRESHOLD = 2

# -----------------------------
# INITIALIZE COMPONENTS
# -----------------------------
detector = PeopleDetector()
tracker = CrowdTracker()
alerts = AlertSystem(density_threshold=DENSITY_THRESHOLD, surge_threshold=SURGE_THRESHOLD)
mqtt = MQTTPublisher()
model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(CAMERA_URL)

# -----------------------------
# MAIN LOOP
# -----------------------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    # --- Detect people using custom detector ---
    count, results = detector.detect(frame)

    # --- Track movement ---
    avg_mag, avg_dir = tracker.compute_flow(frame)

    # --- Check alerts ---
    alert_msgs = alerts.check(count, avg_mag)

    # --- Prepare payload ---
    payload = {
        "camera_id": CAMERA_ID,
        "timestamp": int(time.time()),
        "people_count": count,
        "avg_flow": round(avg_mag, 2),
        "alerts": alert_msgs
    }

    # --- Publish to MQTT ---
    mqtt.publish(payload)

    # --- Debug visualization ---
    annotated = results.plot()
    cv2.putText(annotated, f"Count: {count} Flow: {avg_mag:.2f}",
                (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

    for i, msg in enumerate(alert_msgs):
        cv2.putText(annotated, msg, (20, 80+30*i),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,255), 2)
        push_alert(msg)

    cv2.imshow("Crowd Monitor", annotated)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
