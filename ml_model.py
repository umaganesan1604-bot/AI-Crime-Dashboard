import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

# Load dataset
df = pd.read_csv("crime_data.csv")

# Features
X = df[["District", "Month", "Hour"]]

# Target
y = df["Primary Type"]

# Encode target
encoder = LabelEncoder()
y = encoder.fit_transform(y)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "crime_model.pkl")
joblib.dump(encoder, "label_encoder.pkl")

print("✅ AI Model Trained Successfully!")