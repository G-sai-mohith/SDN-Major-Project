import csv
import matplotlib
matplotlib.use('Agg')   # Works without GUI
import matplotlib.pyplot as plt

print("Starting plot generation...")

labels = []

with open("traffic_log.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        if len(row) >= 4:
            try:
                labels.append(int(float(row[3])))
            except:
                pass

print(f"Total records plotted: {len(labels)}")

x = list(range(len(labels)))
y_normal = [0 if l == 0 else None for l in labels]
y_attack = [1 if l == 1 else None for l in labels]

plt.figure(figsize=(14, 6))
plt.scatter(x, y_normal, s=2, label="Normal")
plt.scatter(x, y_attack, s=2, label="Attack")

plt.yticks([0, 1], ["Normal", "Attack"])
plt.xlabel("Time")
plt.ylabel("Traffic Type")
plt.title("Real-Time Normal vs Attack Traffic Detection")
plt.grid(True)
plt.legend()

plt.savefig("traffic_plot.png", dpi=150, bbox_inches="tight")
plt.close()

print("SUCCESS: Graph saved as traffic_plot.png")
