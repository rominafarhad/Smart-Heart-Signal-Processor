# Kamicheh Pulse 🫀

Kamicheh Pulse is a specialized analysis tool for ECG signals, designed to detect anomalies using VMD (Variational Mode Decomposition) and a ConvGRU neural network model. The primary goal of this tool is to provide fast signal processing and an immediate health status report.

## Key Features
* **Advanced Signal Processing:** Uses VMD to remove baseline noise and isolate core signal components.
* **Intelligent Detection:** Employs a ConvGRU model to analyze temporal features and identify irregular heartbeats.
* **Interactive Dashboard:** Visualizes ECG signals using Plotly with adjustable model parameters.
* **Health Reporting:** Provides a calculated Health Score and medical recommendations based on the current signal analysis.

## Prerequisites
Python 3.9 or higher is required. Install the necessary libraries using the following command:

```bash
pip install -r requirements.txt