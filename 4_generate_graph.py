import pandas as pd
import matplotlib.pyplot as plt
import os

# Check if the training log file exists
if not os.path.exists('training_log.csv'):
    print("❌ 'training_log.csv' not found! Please run '2_train_model.py' first to complete training.")
    exit()

# 1. Read data from CSV file
data = pd.read_csv('training_log.csv')

# Extract values
epochs = data['epoch'] + 1  # Start counting from epoch 1 (not 0)
train_acc = data['accuracy']
val_acc = data['val_accuracy']
train_loss = data['loss']
val_loss = data['val_loss']

# Set plot style
plt.style.use('ggplot')

# --- Graph 1: Accuracy ---
plt.figure(figsize=(10, 6))
plt.plot(epochs, train_acc, 'bo-', label='Training Accuracy', linewidth=2)
plt.plot(epochs, val_acc, 'r*-', label='Validation Accuracy', linewidth=2)
plt.title('Model Accuracy', fontsize=16)
plt.xlabel('Epochs', fontsize=12)
plt.ylabel('Accuracy', fontsize=12)
plt.legend(loc='lower right')
plt.grid(True)
plt.savefig('real_accuracy_graph.png', dpi=300)
print("✅ Accuracy graph saved: real_accuracy_graph.png")

# --- Graph 2: Loss ---
plt.figure(figsize=(10, 6))
plt.plot(epochs, train_loss, 'bo-', label='Training Loss', linewidth=2)
plt.plot(epochs, val_loss, 'r*-', label='Validation Loss', linewidth=2)
plt.title('Model Loss', fontsize=16)
plt.xlabel('Epochs', fontsize=12)
plt.ylabel('Loss', fontsize=12)
plt.legend(loc='upper right')
plt.grid(True)
plt.savefig('real_loss_graph.png', dpi=300)
print("✅ Loss graph saved: real_loss_graph.png")

plt.show()