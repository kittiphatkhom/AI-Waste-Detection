[1] SYSTEM REQUIREMENTS (สิ่งที่ต้องมี)
--------------------------------------------------------------------------
1. Python 3.8 - 3.10
2. Internet Connection (สำหรับการดาวน์โหลด Dataset และ Model Weights)
3. Virtual Environment (venv) *แนะนำอย่างยิ่ง*

[2] INSTALLATION & SETUP (การติดตั้ง)
--------------------------------------------------------------------------
*** สำคัญมาก: กรุณาเปิดใช้งาน Virtual Environment (venv) ก่อนรันคำสั่งใดๆ ***

ขั้นตอนที่ 1: เปิดใช้งาน venv (Activate Environment)
   - สำหรับ Windows (Command Prompt / PowerShell):
     พิมพ์คำสั่ง:  
     1.python -m venv venv 
     2..\venv\Scripts\activate

   - สำหรับ macOS / Linux:
     พิมพ์คำสั่ง:  source venv/bin/activate
     1.python3 -m venv venv
     2.source venv/bin/activate

   (สังเกต: เมื่อเปิดสำเร็จ จะมีคำว่า (venv) ปรากฏอยู่หน้าบรรทัดคำสั่ง)

ขั้นตอนที่ 2: ติดตั้ง Libraries ที่จำเป็น
   เมื่อ Activate venv แล้ว ให้พิมพ์คำสั่งนี้เพื่อติดตั้งเครื่องมือทั้งหมด:
     pip install tensorflow gradio kagglehub bing-image-downloader matplotlib pandas seaborn scikit-learn

[3] HOW TO RUN (ลำดับการรันโปรแกรม)
--------------------------------------------------------------------------
เพื่อให้ระบบทำงานได้สมบูรณ์ กรุณารันไฟล์ตามลำดับดังนี้:

STEP 1: เตรียมฐานข้อมูล (Data Preparation)
   คำสั่ง: python 1_setup_data.py
   หน้าที่: ล้างข้อมูลเก่า, สร้างโฟลเดอร์ระบบ, และดาวน์โหลด Base Dataset จาก Kaggle

STEP 2: เพิ่มบริบทขยะไทย (Data Augmentation)
   คำสั่ง: python 2_fill_data.py
   หน้าที่: ดาวน์โหลดภาพขยะในบริบทไทย (เช่น ถุงแกง, แก้วอเมซอน, กระป๋องบุบ) เข้าสู่ระบบ
   *หมายเหตุ: ขั้นตอนนี้สำคัญมาก เพื่อแก้ปัญหา Bias ของโมเดล

STEP 3: สอนโมเดล (Model Training)
   คำสั่ง: python 3_train_model.py
   หน้าที่: เริ่มกระบวนการ Training จำนวน 10 Epochs
   ผลลัพธ์: จะได้ไฟล์โมเดลที่ดีที่สุดชื่อ 'best_waste_model.h5' และไฟล์ log 'training_log.csv'

STEP 4: ประเมินผล (Evaluation)
   คำสั่ง: python 4_evaluate_matrix.py
   หน้าที่: สร้างตาราง Confusion Matrix เพื่อดูความแม่นยำรายคลาส
   คำสั่ง: python 5_generate_graph.py
   หน้าที่: สร้างกราฟ Accuracy/Loss จากผลการเทรนจริง (Real Data)

STEP 5: ใช้งานจริง (Deployment)
   คำสั่ง: python 6_run_web.py
   หน้าที่: เปิด Web Application (Gradio) รองรับการอัปโหลดไฟล์และการใช้กล้อง Webcam
   การเข้าใช้งาน: เปิดลิงก์ (ลิ้งตัวอย่าง) https://f61acde1769d5f58fe.gradio.live หรือ http://127.0.0.1:7860  ใน Browser (จะขึ้นเเสดงในช่อง Terminal)