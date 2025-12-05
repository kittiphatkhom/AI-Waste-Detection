import os
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import tensorflow as tf
from tensorflow.keras.models import load_model
from sklearn.metrics import classification_report, confusion_matrix
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# 1. Load the model
print("⏳ Loading model for evaluation...")

# Check for the model file (ensure filename matches 'best_waste_model.h5')
if not os.path.exists("best_waste_model.h5"):
    print("❌ Model not found! Please train the model first.")
    exit()

model = load_model("best_waste_model.h5")

# 2. Prepare Validation Data
val_dir = "THAI_WASTE_DATASET/VAL"
batch_size = 32
img_height, img_width = 224, 224

val_datagen = ImageDataGenerator(rescale=1./255)

val_generator = val_datagen.flow_from_directory(
    val_dir,
    target_size=(img_height, img_width),
    batch_size=batch_size,
    class_mode='categorical',
    shuffle=False # Important! Do not shuffle, so predictions align with true labels
)

class_names = list(val_generator.class_indices.keys())

# 3. Predict on all validation images
print("🔍 Making predictions (Predicting)...")
Y_pred = model.predict(val_generator)
y_pred = np.argmax(Y_pred, axis=1) # The class predicted by the AI
y_true = val_generator.classes     # The actual true class (Ground Truth)

# 4. Generate Confusion Matrix
cm = confusion_matrix(y_true, y_pred)

# 5. Plot the heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=class_names, yticklabels=class_names)
plt.title('Confusion Matrix')
plt.ylabel('True Label')
plt.xlabel('Predicted Label')
plt.tight_layout()
plt.savefig('confusion_matrix.png')
print("✅ Confusion matrix saved as 'confusion_matrix.png'")

# 6. Detailed Classification Report (Precision, Recall, F1-score)
print("\n📋 Classification Report:")
print(classification_report(y_true, y_pred, target_names=class_names))