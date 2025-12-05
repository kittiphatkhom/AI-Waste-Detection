import kagglehub
import os
import shutil
import random

# 1. โหลด Dataset
print("⏳ กำลังดาวน์โหลดรูปภาพ... (อาจใช้เวลา 1-2 นาที)")
raw_path = kagglehub.dataset_download("mostafaabla/garbage-classification")
source_dir = os.path.join(raw_path, "garbage_classification")

# 2. เตรียมโฟลเดอร์ 4 ถัง
base_dir = "THAI_WASTE_DATASET"
classes_4 = ["Hazardous", "Organic", "Recycle", "General"]

if os.path.exists(base_dir): shutil.rmtree(base_dir)
os.makedirs(base_dir)

for c in classes_4:
    os.makedirs(os.path.join(base_dir, "TRAIN", c))
    os.makedirs(os.path.join(base_dir, "VAL", c))

# 3. กำหนดว่าจะเอาอะไรลงถังไหน
mapping = {
    "battery": "Hazardous", "biological": "Organic",
    "brown-glass": "Recycle", "green-glass": "Recycle", "white-glass": "Recycle",
    "metal": "Recycle", "plastic": "Recycle", "paper": "Recycle", "cardboard": "Recycle",
    "clothes": "General", "shoes": "General", "trash": "General"
}

print("📦 กำลังแยกขยะลง 4 ถัง...")
for material, bin_type in mapping.items():
    src_path = os.path.join(source_dir, material)
    if not os.path.exists(src_path): continue
    
    images = os.listdir(src_path)
    random.shuffle(images)
    split = int(len(images) * 0.8) 
    
    for i, img in enumerate(images):
        target = "TRAIN" if i < split else "VAL"
        shutil.copy(os.path.join(src_path, img), os.path.join(base_dir, target, bin_type, img))

print(f"✅ เสร็จเรียบร้อย! พร้อมเทรนต่อได้เลย")