# Adaptive ML-Driven Security Framework for SDN

## Project Overview
This project implements a real-time DDoS detection and mitigation framework using Software-Defined Networking (SDN). It utilizes the **Ryu Controller** and **Machine Learning** to classify traffic and block malicious UDP floods while allowing normal TCP/ICMP traffic to pass.

## Key Features
* **Traffic Generation:** Simulates normal and attack traffic using Mininet.
* **ML Detection:** Uses a trained Random Forest/Decision Tree model to classify flows.
* **Automated Mitigation:** Automatically blocks IPs identified as attackers.
* **Real-Time Visualization:** Live dashboard showing traffic patterns.

## How to Run
1.  **Start the Controller:**
    `ryu-manager sdn_controller.py`
2.  **Start the Network Topology:**
    `sudo python3 topology.py`
3.  **Generate Traffic:**
    Use `pingall` to verify connectivity, then use `hping3` for attacks.

## Results
![Traffic Analysis](traffic_plot.png)
*The graph above shows the system distinguishing between Normal (Blue) and Attack (Orange) traffic.*


