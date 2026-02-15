# mqtt_client.py

import paho.mqtt.client as mqtt
import json
import numpy as np

class MQTTPublisher:
    def __init__(self, broker="broker.hivemq.com", port=1883, topic="crowd/topic"):
        """
        Initialize MQTT client and connect to broker.
        """
        self.client = mqtt.Client()
        self.broker = broker
        self.port = port

        self.topic = topic
        self.client.connect(self.broker, self.port)
        print(f"Connected to MQTT broker {self.broker} on port {self.port}")

    def publish(self, data):
        """
        Publish any dictionary as JSON to MQTT.
        Converts numpy.float32 or int to float automatically.
        """
        for key in data:
            if isinstance(data[key], (np.float32, float, int)):
                data[key] = float(data[key])

        json_payload = json.dumps(data)
        self.client.publish(self.topic, json_payload)
        print(f"Published: {json_payload} to topic: {self.topic}")


       