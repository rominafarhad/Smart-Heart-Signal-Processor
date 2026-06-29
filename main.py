import numpy as np

def predict_health(processed_data):
    anomaly_score = np.mean(np.abs(processed_data))
    return anomaly_score

if __name__ == "__main__":
    print("ConvGRU Model Module Loaded.")