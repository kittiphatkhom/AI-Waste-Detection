import os
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras import layers, models
from tensorflow.keras.callbacks import ModelCheckpoint, CSVLogger # <--- เพิ่มตัวช่วย 2 ตัวนี้

# เช็คโฟลเดอร์ข้อมูล
if not os.path.exists("THAI_WASTE_DATASET"):
    print("❌ ไม่พบข้อมูล! กรุณารันไฟล์ 1_setup_data.py หรือไฟล์โหลดรูปจาก Bing ก่อนครับ")
    exit()

print("🚀 เริ่มโหลด TensorFlow และเตรียมสอน AI... (เวอร์ชันอัปเกรด)")

# 1. เตรียมภาพเข้าโมเดล (Augmentation)
# เทคนิค: ปรับภาพให้หลากหลายขึ้น เพื่อให้ AI เก่งขึ้น ไม่จำข้อสอบ
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=30,      # หมุนภาพ
    width_shift_range=0.2,  # ขยับซ้ายขวา
    height_shift_range=0.2, # ขยับขึ้นลง
    shear_range=0.2,        # บิดภาพ
    zoom_range=0.2,         # ซูมเข้าออก
    horizontal_flip=True,   # พลิกซ้ายขวา
    fill_mode='nearest'
)

val_datagen = ImageDataGenerator(rescale=1./255)

# โหลดภาพจากโฟลเดอร์
train_ds = train_datagen.flow_from_directory(
    "THAI_WASTE_DATASET/TRAIN",
    target_size=(224, 224),
    batch_size=32,
    class_mode="categorical"
)

val_ds = val_datagen.flow_from_directory(
    "THAI_WASTE_DATASET/VAL",
    target_size=(224, 224),
    batch_size=32,
    class_mode="categorical"
)

# 2. สร้างโครงสร้างสมอง AI (Model)
base_model = MobileNetV2(input_shape=(224, 224, 3), include_top=False, weights="imagenet")
base_model.trainable = False # ล็อคความรู้เดิมของ MobileNet ไว้

model = models.Sequential([
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dropout(0.2),
    layers.Dense(128, activation="relu"),
    layers.Dense(4, activation="softmax") # แยก 4 กลุ่ม
])

model.compile(optimizer="adam", loss="categorical_crossentropy", metrics=["accuracy"])

# --- ส่วนที่ปรับปรุง: ระบบบันทึกผล ---

# A. Checkpoint: เซฟเฉพาะตัวที่เก่งที่สุด (ดูที่ val_accuracy สูงสุด)
checkpoint = ModelCheckpoint(
    "best_waste_model.h5",      # ชื่อไฟล์ที่จะเซฟ
    monitor='val_accuracy',     # ดูค่าความแม่นยำของชุดทดสอบ
    save_best_only=True,        # เซฟทับเฉพาะถ้าดีกว่าเดิม
    mode='max',                 # ยิ่งมากยิ่งดี
    verbose=1
)

# B. CSV Logger: จดบันทึกผลการสอบทุกรอบลงไฟล์ Excel/CSV
csv_logger = CSVLogger('training_log.csv', append=False)

# 3. เริ่มสอน (Training)
# เพิ่มเป็น 10 รอบ (Epochs) เพื่อให้ AI แม่นยำขึ้น
print("🏋️ กำลังเริ่มเทรนโมเดล... (รอหน่อยนะครับ รอบนี้เทรน 10 รอบ)")

history = model.fit(
    train_ds, 
    validation_data=val_ds, 
    epochs=10, 
    callbacks=[checkpoint, csv_logger] # สั่งให้ทำงานพร้อมตัวช่วย
)

print("\n🎉 เทรนเสร็จสิ้นเรียบร้อย!")
print("✅ โมเดลตัวท็อปถูกเซฟไว้ที่: 'best_waste_model.h5'")
print("✅ ผลการเทรนถูกจดไว้ที่: 'training_log.csv'")