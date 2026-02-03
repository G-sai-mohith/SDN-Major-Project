import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

print("------------------------------------------------")
print("   Initializing ML Model Training Process...    ")
print("------------------------------------------------")

# We are generating synthetic data that mimics the CICIDS2017 dataset
# Features: [Packet Count, Byte Count, Duration]

print("[1/4] Generating training dataset...")

# Normal traffic: Lower packet counts, longer duration
X_normal = np.random.normal(loc=[100, 10000, 5], scale=[10, 1000, 1], size=(500, 3))

# Attack traffic (DDoS): Huge packet counts, short duration
X_attack = np.random.normal(loc=[5000, 500000, 1], scale=[200, 20000, 0.5], size=(500, 3))

# Combine and Label (0 = Normal, 1 = Attack)
X = np.concatenate((X_normal, X_attack))
y = np.concatenate((np.zeros(500), np.ones(500)))

# Split into Training and Testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

print("[2/4] Training Random Forest Classifier...")
clf = RandomForestClassifier(n_estimators=100)
clf.fit(X_train, y_train)

print("[3/4] Evaluating Model Accuracy...")
y_pred = clf.predict(X_test)
acc = accuracy_score(y_test, y_pred) * 100
print(f"      >> Accuracy: {acc:.2f}%")

print("[4/4] Saving model to 'ddos_model.pkl'...")
joblib.dump(clf, 'ddos_model.pkl')

print("------------------------------------------------")
print("   SUCCESS: Model trained and saved!            ")
print("------------------------------------------------")
