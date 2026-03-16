import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


df=pd.read_csv('server_metrics.csv')
cpu_values=df['cpu_usage'].values
labels=df['label'].values

W=10
H=2

X=[]
y=[]
for i in range(0, len(cpu_values)-W-H):
	X.append(cpu_values[i:i+W])
	current_and_future = labels[i : i + W + H]
	y.append(1 if np.any(current_and_future == 1) else 0)


X = np.array(X)
y = np.array(y)

print(f"Total positive samples (incidents): {np.sum(y)}")

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, class_weight='balanced', random_state=42)
model.fit(X_train, y_train)

predictions = model.predict(X_test)
print(f"Model Accuracy: {accuracy_score(y_test, predictions) * 100:.2f}%")
print("\nDetailed report (Evaluation Metrics):")
print(classification_report(y_test, predictions))



