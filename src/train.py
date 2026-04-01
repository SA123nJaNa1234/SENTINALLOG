import os
from .data_loader import prepare_training_data
from .model import build_sentinel_model
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
from sklearn.metrics import confusion_matrix
import numpy as np

# --- CONFIGURATION ---
DATA_PATH = "data/processed/nginx_attack_dataset.csv"
DEV_MODE = False  # Set to False for the final overnight run
SAMPLE_SIZE = 50000 if DEV_MODE else None
EPOCHS = 5 if DEV_MODE else 20
BATCH_SIZE = 256 # Higher batch size = faster training on GPU/Modern CPUs

# 1. Load Data
X_train, X_val, X_test, y_train, y_val, y_test, vocab_size = prepare_training_data(DATA_PATH, sample_size=SAMPLE_SIZE)

# 2. Build Model
model = build_sentinel_model(vocab_size)

# 3. Callbacks
callbacks = [
    EarlyStopping(monitor='val_loss', patience=2, restore_best_weights=True),
    ModelCheckpoint('src/best_sentinel_model.keras', monitor='val_loss', save_best_only=True)
]

# 4. Fast Train
print(f"🚀 Running {'DEVELOPMENT' if DEV_MODE else 'PRODUCTION'} Training...")
model.fit(
    X_train, y_train,
    validation_data=(X_val, y_val),
    epochs=EPOCHS,
    batch_size=BATCH_SIZE,
    callbacks=callbacks
)

# 5. Quick Eval
metrics = model.evaluate(X_test, y_test)
print(f"\n✅ Iteration Complete. Accuracy: {metrics[1]:.4f}")

print("\n🔍 Generating Confusion Matrix...")

    
    
y_pred = (model.predict(X_test) > 0.5).astype(int)

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print("            Predicted 0    Predicted 1")
print(f"Actual 0      {cm[0][0]}           {cm[0][1]}")
print(f"Actual 1      {cm[1][0]}           {cm[1][1]}")
    

