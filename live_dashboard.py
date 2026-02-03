import matplotlib.pyplot as plt
import matplotlib.animation as animation
import pandas as pd
import os

# Setup the figure
fig = plt.figure(figsize=(10, 8))
ax1 = fig.add_subplot(2, 1, 1) # Top graph: Packet Volume
ax2 = fig.add_subplot(2, 1, 2) # Bottom graph: Threat Level

log_file = 'traffic_data.csv'

def animate(i):
    if not os.path.exists(log_file):
        print("Waiting for data...")
        return

    try:
        # Read the CSV (handle bad lines gracefully)
        data = pd.read_csv(log_file, on_bad_lines='skip')

        # Keep only the last 30 entries so the graph moves
        data = data.tail(30)

        if not data.empty:
            x = range(len(data))
            packets = data['PacketCount']
            predictions = data['Prediction'] # 0 or 1

            # --- Top Graph: Traffic Volume ---
            ax1.clear()
            ax1.plot(x, packets, color='blue', linewidth=2, label='Packet Volume')
            ax1.set_title('Real-Time Network Traffic')
            ax1.set_ylabel('Packets / sec')
            ax1.legend(loc='upper left')
            ax1.grid(True, linestyle='--', alpha=0.6)

            # --- Bottom Graph: Attack Detection ---
            ax2.clear()
            # Create colors: Green for safe (0), Red for attack (1)
            colors = ['green' if p == 0 else 'red' for p in predictions]

            ax2.scatter(x, predictions, c=colors, s=100, label='Status')
            ax2.set_title('DDoS Attack Detection (1 = Attack, 0 = Normal)')
            ax2.set_yticks([0, 1])
            ax2.set_yticklabels(['Normal', 'Attack'])
            ax2.set_xlabel('Time (Events)')
            ax2.grid(True, axis='y')

    except Exception as e:
        pass # Ignore read errors while file is being written to

# Update every 1000ms (1 second)
ani = animation.FuncAnimation(fig, animate, interval=1000)

print("Starting Dashboard...")
plt.tight_layout()
plt.show()
