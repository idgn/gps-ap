cd C:\Users\IDGN\Desktop\gps-app

# Créez app.py
@'
from flask import Flask, render_template
from flask_socketio import SocketIO, emit
from datetime import datetime

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

positions = []

@app.route('/')
def index():
    return render_template("index.html")

@socketio.on('connect')
def handle_connect():
    emit('message', {'data': 'Connected!'})

@socketio.on('gps_data')
def handle_gps(data):
    positions.append({
        'lat': data.get('lat', 48.8566),
        'lng': data.get('lng', 2.3522),
        'time': datetime.now().isoformat()
    })
    emit('new_position', data, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0')
'@ | Out-File -FilePath app.py -Encoding UTF8

# Créez le dossier templates
mkdir templates

# Créez index.html
@'
<!DOCTYPE html>
<html>
<head>
    <title>GPS Tracker</title>
    <script src="https://cdn.socket.io/4.5.4/socket.io.min.js"></script>
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
    <style>
        #map { height: 500px; }
        button { padding: 10px; margin: 5px; }
    </style>
</head>
<body>
    <h1>GPS Tracker</h1>
    <button onclick="simulate()">Simuler GPS</button>
    <div id="map"></div>
    
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <script>
        const socket = io();
        const map = L.map('map').setView([48.8566, 2.3522], 13);
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);
        
        function simulate() {
            setInterval(() => {
                const data = {
                    lat: 48.8566 + (Math.random() - 0.5) * 0.01,
                    lng: 2.3522 + (Math.random() - 0.5) * 0.01
                };
                socket.emit('gps_data', data);
            }, 1000);
        }
        
        socket.on('new_position', (data) => {
            L.marker([data.lat, data.lng]).addTo(map)
                .bindPopup(`Position: ${data.lat.toFixed(6)}, ${data.lng.toFixed(6)}`);
            map.setView([data.lat, data.lng], 15);
        });
    </script>
</body>
</html>
'@ | Out-File -FilePath templates\index.html -Encoding UTF8

# Créez requirements.txt
@'
Flask==2.3.3
Flask-SocketIO==5.3.4
eventlet==0.33.3
'@ | Out-File -FilePath requirements.txt -Encoding UTF8

# Créez .gitignore
@'
__pycache__/
*.pyc
venv/
.env
*.log
'@ | Out-File -FilePath .gitignore -Encoding UTF8