# Adaptive ML-Driven Security Framework for SDN

## Live Demo
Will be added soon

---

## Overview
This project implements a real-time DDoS detection and mitigation system using Software-Defined Networking (SDN) and Machine Learning.

The system monitors network traffic, classifies flows as normal or malicious, and automatically blocks attack sources (e.g., UDP flood attacks) while allowing legitimate TCP/ICMP traffic.

---

## Key Features
- Real-time traffic monitoring using Ryu SDN Controller  
- Machine Learning-based classification (Random Forest / Decision Tree)  
- Automated mitigation by dynamically blocking malicious IPs  
- Traffic simulation using Mininet  
- Live visualization of network traffic patterns  

---

## Tech Stack
- Python  
- Ryu Controller  
- Mininet  
- Scikit-learn  
- OpenFlow  

---

## Results & Visualization

![Traffic Analysis](traffic_plot.png)

- Successfully distinguished between Normal (Blue) and Attack (Orange) traffic  
- Achieved 100% classification accuracy on synthetic dataset  
- Real-time detection and mitigation of UDP flood attacks  

---

## Note on Accuracy
The model achieved 100% accuracy because the dataset was synthetically generated with clearly separable traffic patterns.

In real-world scenarios, traffic patterns often overlap, making perfect accuracy unrealistic. This project simulates volumetric DDoS attacks, where the distinction between normal and malicious traffic is intentionally clear.

---

## Real-World Applications
- Enterprise network security  
- Cloud infrastructure protection  
- Data center traffic monitoring  
- Intrusion detection systems  

---

## How to Run

```bash
ryu-manager sdn_controller.py
sudo python3 topology.py
pingall
# simulate attack
hping3 ...
