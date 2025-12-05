from bing_image_downloader import downloader
import os
import shutil
import random

# กำหนดเส้นทาง Dataset ของเรา
base_dataset_dir = "THAI_WASTE_DATASET"

# เช็คก่อนว่ามีโฟลเดอร์ปลายทางไหม (ป้องกัน Error)
if not os.path.exists(base_dataset_dir):
    print(f"❌ ไม่พบโฟลเดอร์ {base_dataset_dir}! กรุณารันไฟล์ 1_setup_data.py ก่อนครับ")
    exit()

# กำหนดคำค้นหา (รวม Keywords เดิม + ของใหม่ที่เน้นบริบทไทย)
search_queries = {
    "Hazardous": [
        # ของเดิม
        "waste light bulb",         # หลอดไฟทิ้ง
        "spray can garbage",        # กระป๋องสเปรย์
        "pesticide bottle waste",   # ขวดฆ่าแมลง
        "used batteries waste",     # ถ่านไฟฉายเก่า
        "expired medicine waste",   # ยาหมดอายุ
        # เพิ่มบริบทไทย & ของใช้ในบ้าน
        "insecticide spray can waste",  # สเปรย์ฉีดมด/ยุง
        "used medical face mask trash", # หน้ากากอนามัยใช้แล้ว
        "nail polish bottle waste",     # ขวดน้ำยาทาเล็บ
        "button battery waste"          # ถ่านกระดุม
    ],
    "General": [
        # ของเดิม
        "snack wrapper waste",      # ซองขนม
        "plastic bag garbage",      # ถุงพลาสติกเปื้อน
        "foam food container waste", # กล่องโฟม
        "instant noodle cup waste", # ถ้วยมาม่า
        "candy wrapper trash",      # เปลือกลูกอม
        # เพิ่มบริบทไทย (สำคัญมาก!)
        "plastic curry bag waste thailand",  # ถุงแกง (Signature ของขยะไทย)
        "dirty foam food container waste",   # กล่องโฟมเปื้อนอาหาร
        "used wooden skewer trash",          # ไม้ลูกชิ้น
        "lays chips bag thailand waste",     # ซองเลย์ไทย
        "used tissue paper ball",            # ทิชชู่ขยำ
        "plastic straw waste"                # หลอดพลาสติก
    ],
    "Recycle": [
        # ของเดิม
        "crushed plastic bottle",   # ขวดพลาสติกบี้
        "cardboard box waste",      # ลังกระดาษ
        "glass bottle waste",       # ขวดแก้ว
        "aluminum can waste",       # กระป๋องน้ำอัดลม
        "office paper waste",       # กระดาษใช้แล้ว
        # เพิ่มแบรนด์ที่เจอบ่อยในไทย
        "amazon cafe cup waste",              # แก้วอเมซอน
        "7-11 plastic cup waste",             # แก้วเซเว่น
        "beer chang can crushed",             # กระป๋องเบียร์ช้าง
        "uht milk box waste",                 # กล่องนม UHT
        "yakult bottle waste"                 # ขวดยาคูลท์
    ],
    "Organic": [
        # ของเดิม
        "rotten fruit waste",       # ผลไม้เน่า
        "vegetable peel waste",     # เปลือกผัก
        "food scraps garbage",      # เศษอาหาร
        "fish bone waste",          # ก้างปลา
        "banana peel waste",        # เปลือกกล้วย
        # เพิ่มผลไม้เมืองร้อน
        "durian shell waste",                 # เปลือกทุเรียน
        "coconut shell garbage",              # กะลามะพร้าว
        "rambutan peel waste",                # เปลือกเงาะ
        "withered flower garland trash",      # พวงมาลัยเหี่ยว
        "mango peel waste"                    # เปลือกมะม่วง
    ]
}

print("🚀 เริ่มภารกิจเติมขยะให้ครบ 4 ถัง (ฉบับอัปเกรด Thai Context)...")

temp_download_dir = "temp_downloads"

# วนลูปตามประเภทถัง
for bin_type, keywords in search_queries.items():
    print(f"\n🗑️  กำลังหาของใส่ถัง: {bin_type} ...")
    
    for query in keywords:
        print(f"   🔎 ค้นหา: '{query}'")
        
        # ดาวน์โหลดรูป (จำกัดคำละ 30 รูป)
        downloader.download(
            query, 
            limit=30, 
            output_dir=temp_download_dir, 
            adult_filter_off=True, 
            force_replace=False, 
            timeout=5, 
            verbose=False
        )
        
        # ย้ายรูปเข้า Dataset ของเรา
        source_folder = os.path.join(temp_download_dir, query)
        
        if os.path.exists(source_folder):
            files = os.listdir(source_folder)
            count = 0
            
            for f in files:
                if f.lower().endswith(('.png', '.jpg', '.jpeg')):
                    # สุ่มว่าจะลง Train หรือ Val (80/20)
                    split_folder = "VAL" if random.random() < 0.2 else "TRAIN"
                    dest_folder = os.path.join(base_dataset_dir, split_folder, bin_type)
                    
                    # ตรวจสอบว่ามีโฟลเดอร์ปลายทางไหม (กันเหนียว)
                    if not os.path.exists(dest_folder):
                        os.makedirs(dest_folder)
                    
                    # สร้างชื่อไฟล์ใหม่กันซ้ำ (เพิ่ม prefix 'bing_thai' เพื่อให้รู้แหล่งที่มา)
                    new_name = f"bing_thai_{bin_type}_{random.randint(10000,99999)}_{f}"
                    
                    try:
                        shutil.move(os.path.join(source_folder, f), os.path.join(dest_folder, new_name))
                        count += 1
                    except Exception as e:
                        print(f"      ⚠️ ย้ายไฟล์ไม่ได้: {e}")
            
            print(f"      ✅ เพิ่ม {count} รูป เข้าสู่ {bin_type}")

# ลบโฟลเดอร์ชั่วคราวทิ้ง
if os.path.exists(temp_download_dir):
    shutil.rmtree(temp_download_dir)

print("\n🎉 เสร็จสิ้นภารกิจ! ข้อมูลแน่นปึ้ก ครบเครื่องเรื่องขยะไทย!")
print("👉 สำคัญ: อย่าลืมลบไฟล์ 'best_waste_model.h5' หรือ 'my_waste_model.h5' ตัวเก่าทิ้ง ก่อนรัน 2_train_model.py ใหม่นะครับ!")