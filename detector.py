from ultralytics import YOLO

class PeopleDetector:
    def __init__(self, model_path="yolov8n.pt"):
        self.model = YOLO(model_path)

    def detect(self, frame):
        results = self.model(frame, verbose=False)[0]
        people = [box for box in results.boxes if int(box.cls[0]) == 0]
        return len(people), results
