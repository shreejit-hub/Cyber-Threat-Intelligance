from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd
import os
from datetime import datetime

app = Flask(__name__)

# Load the pre-trained model
model_path = 'model.pkl'
if os.path.exists(model_path):
    model = joblib.load(model_path)
else:
    raise FileNotFoundError("Model file not found. Please run train_model.py first.")

# In-memory storage for stats and recent detections
stats = {
    'total_packets': 0,
    'total_threats': 0,
    'recent_logs': [] # Store last 20 detections
}

@app.route('/')
def dashboard():
    """Serve the dashboard interface."""
    return render_template('index.html')

@app.route('/api/stats')
def get_stats():
    """API endpoint for the dashboard to fetch real-time stats."""
    threat_percentage = 0
    if stats['total_packets'] > 0:
        threat_percentage = (stats['total_threats'] / stats['total_packets']) * 100
    
    return jsonify({
        'total_packets': stats['total_packets'],
        'total_threats': stats['total_threats'],
        'threat_percentage': round(threat_percentage, 2),
        'recent_logs': stats['recent_logs']
    })

@app.route('/simulate_input', methods=['POST'])
def simulate_input():
    """Receive incoming packet metadata and perform anomaly detection."""
    try:
        data = request.get_json()
        
        # Extract features
        packet_size = data.get('packet_size')
        duration = data.get('duration')
        protocol = data.get('protocol')
        
        if None in [packet_size, duration, protocol]:
            return jsonify({'error': 'Missing features in request'}), 400
            
        # Prepare for prediction
        features = pd.DataFrame([[packet_size, duration, protocol]], 
                                columns=['packet_size', 'duration', 'protocol'])
        
        # Predict
        prediction = int(model.predict(features)[0])
        
        # Update stats
        stats['total_packets'] += 1
        if prediction == 1:
            stats['total_threats'] += 1
            
        # Add to recent logs
        log_entry = {
            'timestamp': datetime.now().strftime('%H:%M:%S'),
            'packet_size': packet_size,
            'duration': round(duration, 4),
            'protocol': 'TCP' if protocol == 6 else 'UDP' if protocol == 17 else 'Other',
            'prediction': 'Attack' if prediction == 1 else 'Normal'
        }
        stats['recent_logs'].insert(0, log_entry)
        stats['recent_logs'] = stats['recent_logs'][:20] # Keep last 20
        
        return jsonify({
            'prediction': prediction,
            'message': 'Threat detected!' if prediction == 1 else 'Traffic normal.'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("CTI Server starting...")
    print("Limitations Acknowledged:")
    print("- Synthetic Dependency: Relying on generated data.")
    print("- Metadata Only: No Deep Packet Inspection.")
    print("- Category Scope: DDoS and Brute Force only.")
    print("- Single-Node: Running on localhost.")
    app.run(debug=True, port=5000)
