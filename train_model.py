"""Train and evaluate the crop recommendation baseline model."""
from pathlib import Path
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "crop_recommendation.csv"
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
features = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
X_train, X_test, y_train, y_test = train_test_split(
    df[features], df["label"], test_size=0.20, random_state=42,
    stratify=df["label"]
)
model = RandomForestClassifier(
    n_estimators=250, random_state=42, class_weight="balanced"
)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print(f"Hold-out accuracy on this educational synthetic dataset: {accuracy_score(y_test, predictions):.3f}")
print(classification_report(y_test, predictions))
joblib.dump(model, MODEL_DIR / "crop_model.joblib")
print("Saved model to models/crop_model.joblib")
