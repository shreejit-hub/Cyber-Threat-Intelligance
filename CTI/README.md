# Cyber Threat Intelligence (CTI) System

A "Next-Gen" real-time network anomaly detection system that uses Machine Learning to identify potential threats in simulated network traffic.

## 🚀 Overview
This project simulates a Cyber Threat Intelligence center. It consists of a traffic generator that mimics network flow, a Flask-based backend that analyzes metadata using a Random Forest model, and a real-time web dashboard for visualization.

## 🏗️ How the Project Works

### 1. Data Generation & Model Training
The system uses `train_model.py` to create a synthetic dataset inspired by the **CIC-IDS2017** dataset. 
- **Features Analyzed**: Packet Size, Connection Duration, and Protocol (TCP/UDP).
- **Model**: A Random Forest Classifier trained to distinguish between "Normal" traffic and "Attack" patterns (DDoS and Brute Force).
- **Output**: A serialized model file (`model.pkl`) used for real-time inference.

### 2. Traffic Simulation
The `attack_simulator.py` script acts as the "network". It:
- Reads the synthetic dataset line-by-line.
- Sends packet metadata as JSON via HTTP POST requests to the backend.
- Adds random **jitter** (0.5s - 2.0s) to simulate realistic, non-uniform network traffic.

### 3. Detection Engine
The Flask server in `app.py` receives the metadata:
- It passes the incoming features through the trained Random Forest model.
- **Latency**: Processing is optimized for low-latency (< 50ms) by focusing strictly on header-level metadata.
- **Classification**: Each packet is instantly labeled as `Normal` or `Attack`.

### 4. Real-Time Dashboard
The web interface (`templates/index.html`) provides a high-tech visual hierarchy:
- **Auto-Refresh**: Polls the backend every 2 seconds for updated stats.
- **Visual Alerts**: Uses a color-coded status bar (Green: Safe, Yellow: Warning, Red: High Alert).
- **Activity Log**: Displays the last 20 detected packets with timestamps and metadata.

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.x
- Required libraries: `pandas`, `numpy`, `scikit-learn`, `flask`, `requests`, `joblib`

Install dependencies:
```bash
pip install pandas numpy scikit-learn flask requests joblib
```

### Running the System
Follow these steps in order:

1. **Train the Model**:
   ```bash
   python train_model.py
   ```
   *This creates the `synthetic_data.csv` and `model.pkl` files.*

2. **Start the CTI Server**:
   ```bash
   python app.py
   ```
   *The dashboard will be available at `http://127.0.0.1:5000`.*

3. **Start the Traffic Simulator**:
   Open a new terminal and run:
   ```bash
   python attack_simulator.py
   ```
   *You will see the packets being sent and detected in the terminal.*

## ⚠️ Known Drawbacks & Limitations
- **Synthetic Dependency**: Relies on generated data rather than live network capturing (no `libpcap`/`scapy` integration).
- **Metadata Only**: Classification is based solely on packet headers; it does not perform Deep Packet Inspection (DPI) and cannot detect payload-based attacks like SQL injection.
- **Category Scope**: Detection is currently limited to simulated DDoS and Brute Force patterns.
- **Single-Node**: Designed for localhost deployment and not optimized for high-throughput distributed environments.

## 📂 Project Structure
- `app.py`: Flask backend and detection API.
- `train_model.py`: Synthetic data generator and ML training script.
- `attack_simulator.py`: Network traffic simulation script.
- `templates/index.html`: Dashboard UI.
- `model.pkl`: Pre-trained Random Forest model (generated).
- `synthetic_data.csv`: The training dataset (generated).
