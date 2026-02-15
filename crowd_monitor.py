import time

class AlertSystem:
    def __init__(self, density_threshold=20, surge_threshold=2.5):
        self.density_threshold = density_threshold
        self.surge_threshold = surge_threshold

    def check(self, people_count, avg_flow):
        alerts = []
        if people_count > self.density_threshold:
            alerts.append("⚠️ High crowd density detected!")

        if avg_flow > self.surge_threshold:
            alerts.append("🚨 Sudden surge in movement!")

        return alerts
