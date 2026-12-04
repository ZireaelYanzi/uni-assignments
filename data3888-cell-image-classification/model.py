import cv2
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, KFold
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.preprocessing import StandardScaler
from pathlib import Path
import xgboost as xgb

script_dir = Path(__file__).parent.resolve()
base_dir = script_dir 

if not base_dir.exists():
    raise FileNotFoundError(
        f"❌ Data directory not found!\n"
        f"Expected path: {base_dir.resolve()}\n"
        f"Please make sure CD4+_T_Cells and Invasive_Tumor are in the same folder as model.py"
    )

print(f"✅ Using data directory: {base_dir.resolve()}")

categories = ['CD4+_T_Cells', 'Invasive_Tumor']  

X = []
y = []
IMG_SIZE = 64

print("\nLoading images and extracting features...")

for label, category in enumerate(categories):
    folder_path = base_dir / category
    
    if not folder_path.exists():
        print(f"Warning: Directory not found - {folder_path}")
        continue

    for img_path in folder_path.iterdir():
        if img_path.suffix.lower() in {'.png', '.jpg', '.jpeg'}:
            img = cv2.imread(str(img_path))
            
            if img is not None:
                img_resized = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
                
                hist = cv2.calcHist([img_resized], [0, 1, 2], None, [8, 8, 8], [0, 256, 0, 256, 0, 256])
                features = hist.flatten()
                
                X.append(features)
                y.append(label)

X = np.array(X)
y = np.array(y)

print(f"✅ Successfully loaded {len(X)} images.")
print(f"Class distribution (0=Immune, 1=Tumour): {np.bincount(y)}")

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    "XGBoost": xgb.XGBClassifier(eval_metric='logloss', random_state=42)
}

print("\n--- Cross-Validation Results (5-fold) ---")
kf = KFold(n_splits=5, shuffle=True, random_state=42)

cv_results = {}
for name, model in models.items():
    cv_accuracy = cross_val_score(model, X_train, y_train, cv=kf, scoring='accuracy').mean()
    cv_sensitivity = cross_val_score(model, X_train, y_train, cv=kf, scoring='recall').mean()
    
    cv_results[name] = {'accuracy': cv_accuracy, 'sensitivity': cv_sensitivity}
    
    print(f"{name}:")
    print(f"  Accuracy:    {cv_accuracy:.4f}")
    print(f"  Sensitivity: {cv_sensitivity:.4f}\n")

best_model_name = max(cv_results, key=lambda k: cv_results[k]['sensitivity'])
print(f"✅ Best model by Sensitivity: {best_model_name} "
      f"({cv_results[best_model_name]['sensitivity']:.4f})")

print(f"\n--- Final Model ({best_model_name}) on Unseen Test Set ---")

final_model = models[best_model_name]
final_model.fit(X_train, y_train)

y_pred = final_model.predict(X_test)

print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
print("\nClassification Report:\n", classification_report(y_test, y_pred, target_names=categories))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))