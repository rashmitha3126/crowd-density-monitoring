from flask import Flask, render_template
from flask_socketio import SocketIO

app = Flask(__name__)
socketio = SocketIO(app)

@app.route('/')
def index():
    return "<h2>Crowd Monitoring Dashboard</h2><p>Check MQTT data for alerts.</p>"

def push_alert(alert_msg):
    socketio.emit('alert', {'message': alert_msg})
    from flask import Flask, render_template
from flask_socketio import SocketIO

app = Flask(__name__)
socketio = SocketIO(app)

@app.route('/')
def index():
    return "<h2>Crowd Monitoring Dashboard</h2><p>Check MQTT data for alerts.</p>"

def push_alert(alert_msg):
    socketio.emit('alert', {'message': alert_msg})

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000)

def push_alert(message: str):
    print(f"[ALERT] {message}")

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000)
