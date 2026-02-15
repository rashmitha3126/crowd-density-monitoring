import cv2
import numpy as np

class CrowdTracker:
    def __init__(self):
        self.prev_gray = None

    def compute_flow(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        if self.prev_gray is None:
            self.prev_gray = gray
            return 0.0, (0,0)

        flow = cv2.calcOpticalFlowFarneback(self.prev_gray, gray,
                                            None, 0.5, 3, 15, 3, 5, 1.2, 0)
        mag, ang = cv2.cartToPolar(flow[...,0], flow[...,1])
        avg_mag = np.mean(mag)
        avg_dir = np.mean(ang)
        self.prev_gray = gray
        return avg_mag, avg_dir
