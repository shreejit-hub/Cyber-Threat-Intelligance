import pandas as pd
import requests
import time
import random
import os

# API Endpoint
URL = "http://127.0.0.1:5000/simulate_input"

def simulate_traffic():
    """
    Read synthetic dataset and send it to the Flask server with jitter.
    """
    csv_path = 'synthetic_data.csv'
    if not os.path.exists(csv_path):
        print(f"Error: {csv_path} not found. Run train_model.py first.")
        return

    print(f"Loading data from {csv_path}...")
    df = pd.read_csv(csv_path)
    
    # Shuffle the data to mix normal and attack traffic
    df = df.sample(frac=1).reset_index(drop=True)

    print("Starting traffic simulation...")
    print("Press Ctrl+C to stop.")

    try:
        for index, row in df.iterrows():
            payload = {
                'packet_size': int(row['packet_size']),
                'duration': float(row['duration']),
                'protocol': int(row['protocol'])
            }
            
            try:
                response = requests.post(URL, json=payload)
                if response.status_code == 200:
                    result = response.json()
                    status = "ATTACK DETECTED!" if result['prediction'] == 1 else "Normal traffic"
                    print(f"[{index}] Sent packet (Size: {payload['packet_size']}, Dur: {payload['duration']:.4f}) -> {status}")
                else:
                    print(f"[{index}] Error: Server returned {response.status_code}")
            except requests.exceptions.ConnectionError:
                print(f"[{index}] Error: Could not connect to server at {URL}. Make sure app.py is running.")
                time.sleep(2)
                continue

            # Random jitter between 0.5 and 2 seconds
            jitter = random.uniform(0.5, 2.0)
            time.sleep(jitter)
            
    except KeyboardInterrupt:
        print("\nSimulation stopped by user.")

if __name__ == "__main__":
    simulate_traffic()
