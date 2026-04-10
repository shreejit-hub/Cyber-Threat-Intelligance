import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# Set random seed for reproducibility
np.random.seed(42)

def generate_synthetic_data(num_samples=1000):
    """
    Generate synthetic network traffic data inspired by CIC-IDS2017.
    Features: Packet Size, Connection Duration, Protocol (6=TCP, 17=UDP)
    Classes: 0 = Normal, 1 = Attack (DDoS or Brute Force)
    """
    data = []
    
    for _ in range(num_samples):
        # Determine if this sample is an attack (30% chance)
        is_attack = np.random.choice([0, 1], p=[0.7, 0.3])
        
        if is_attack == 0:
            # Normal traffic: moderate packet size, short to medium duration
            packet_size = np.random.randint(40, 1500)
            duration = np.random.uniform(0.01, 2.0)
            protocol = np.random.choice([6, 17]) # TCP or UDP
        else:
            # Attack traffic (DDoS or Brute Force)
            attack_type = np.random.choice(['DDoS', 'Brute Force'])
            if attack_type == 'DDoS':
                # DDoS: high packet size, very short duration (flooding)
                packet_size = np.random.randint(1500, 5000)
                duration = np.random.uniform(0.001, 0.1)
                protocol = 6 # Often TCP for certain DDoS types
            else:
                # Brute Force: small packet size, consistent duration
                packet_size = np.random.randint(40, 200)
                duration = np.random.uniform(0.1, 0.5)
                protocol = 6 # TCP
        
        data.append([packet_size, duration, protocol, is_attack])
    
    df = pd.DataFrame(data, columns=['packet_size', 'duration', 'protocol', 'label'])
    return df

def train_and_save_model():
    print("Generating synthetic dataset...")
    df = generate_synthetic_data(2000)
    
    # Save the dataset to CSV
    csv_path = 'synthetic_data.csv'
    df.to_csv(csv_path, index=False)
    print(f"Dataset saved to {csv_path}")
    
    # Split features and target
    X = df[['packet_size', 'duration', 'protocol']]
    y = df['label']
    
    print("Training Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
    model.fit(X, y)
    
    # Save the model
    model_path = 'model.pkl'
    joblib.dump(model, model_path)
    print(f"Model saved to {model_path}")
    
    # Display some stats
    print(f"Model Accuracy (on train set): {model.score(X, y):.4f}")
    print("\nLimitations Acknowledged:")
    print("- Synthetic Dependency: Relying on generated data, not live capturing.")
    print("- Metadata Only: Only header features (size, duration, protocol) are used.")
    print("- Category Scope: Limited to simulated DDoS and Brute Force patterns.")
    print("- Single-Node: Designed for localhost deployment.")

if __name__ == "__main__":
    train_and_save_model()
