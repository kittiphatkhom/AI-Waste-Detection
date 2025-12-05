import gradio as gr
import tensorflow as tf
import numpy as np
import os
from tensorflow.keras.models import load_model

# --- 1. โหลดโมเดล ---
print("⏳ กำลังโหลดระบบ AI...")

# [แก้ไข] เปลี่ยนชื่อไฟล์ให้ตรงกันเป็น best_waste_model.h5
model_filename = "best_waste_model.h5"

if not os.path.exists(model_filename):
    print(f"❌ ไม่พบไฟล์ '{model_filename}' ! กรุณารันไฟล์ 3_train_model.py ก่อนครับ")
    exit()

try:
    model = load_model(model_filename)
    print("✅ โหลดโมเดลสำเร็จ!")
except Exception as e:
    print(f"❌ เกิดข้อผิดพลาดตอนโหลดโมเดล: {e}")
    exit()

class_names = ['General (ทั่วไป)', 'Hazardous (อันตราย)', 'Organic (เปียก)', 'Recycle (รีไซเคิล)']

# --- 2. ฟังก์ชันคำนวณ ---
def classify_waste(image):
    if image is None:
        return None, "⚠️ กรุณาถ่ายรูป หรือ อัปโหลดรูปภาพก่อนกดวิเคราะห์ครับ"
    
    # แปลงภาพให้เข้ากับโมเดล (224x224)
    img_resized = tf.image.resize(image, (224, 224))
    img_array = tf.keras.preprocessing.image.img_to_array(img_resized)
    img_array = tf.expand_dims(img_array, 0) / 255.0
    
    prediction = model.predict(img_array)[0]
    
    result = {class_names[i]: float(prediction[i]) for i in range(4)}
    top_class = class_names[np.argmax(prediction)]
    confidence = np.max(prediction) * 100
    
    advice_title, advice_desc, color_box = "", "", ""
    
    if "Hazardous" in top_class:
        advice_title = "⛔ ขยะอันตราย (Hazardous)"
        advice_desc = "โปรดแยกใส่ถุงแดง หรือทิ้งในจุดรับทิ้งขยะอันตรายเท่านั้น ห้ามทิ้งรวมกับขยะอื่น"
        color_box = "#ef4444"
    elif "Organic" in top_class:
        advice_title = "🍃 ขยะอินทรีย์/ขยะเปียก (Organic)"
        advice_desc = "สามารถนำไปทำปุ๋ยหมัก หรือทิ้งลงถังเขียวสำหรับเศษอาหาร"
        color_box = "#22c55e"
    elif "Recycle" in top_class:
        advice_title = "♻️ ขยะรีไซเคิล (Recycle)"
        advice_desc = "ขวดพลาสติก/แก้ว/กระดาษ : ควรล้างให้สะอาดและบีบให้แบนก่อนทิ้งลงถังเหลือง"
        color_box = "#eab308"
    else:
        advice_title = "🔵 ขยะทั่วไป (General)"
        advice_desc = "ขยะที่ย่อยสลายยากและไม่คุ้มรีไซเคิล ให้ทิ้งลงถังน้ำเงิน"
        color_box = "#3b82f6"

    html_output = f"""
    <div style="background-color: {color_box}; padding: 20px; border-radius: 12px; color: white; text-align: center; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
        <h2 style="margin:0; font-size: 24px; font-weight: bold;">{advice_title}</h2>
        <p style="font-size: 18px; margin-top: 10px;">{advice_desc}</p>
        <p style="font-size: 14px; opacity: 0.9; margin-top: 5px;">ความมั่นใจ: {confidence:.2f}%</p>
    </div>
    """
    return result, html_output

# --- 3. หน้าเว็บ (Interface) ---
theme = gr.themes.Soft(
    primary_hue="emerald",
    neutral_hue="slate",
).set(
    body_background_fill="#f0fdf4",
    block_radius="12px",
    button_primary_background_fill="#10b981",
    button_primary_text_color="white" 
)

custom_css = """
footer {visibility: hidden}
.gradio-container {max_width: 1200px !important; margin: auto;}
h1 {text-align: center; color: #047857; font-weight: 800 !important;}
"""

with gr.Blocks(theme=theme, css=custom_css, title="EcoScan - AI แยกขยะ") as demo:
    
    gr.Markdown("# 🌿 EcoScan: AI Waste Detection")
    gr.Markdown("<p style='text-align: center; color: #64748b;'>เลือกวิธีนำเข้ารูปภาพด้านล่าง (อัปโหลด หรือ ถ่ายรูป)</p>")
    
    with gr.Row():
        # --- คอลัมน์ซ้าย: ส่วน Input (แยก Tab) ---
        with gr.Column(scale=1):
            with gr.Tabs():
                
                # Tab 1: อัปโหลดไฟล์
                with gr.TabItem("📁 อัปโหลด / วางรูป"):
                    image_upload = gr.Image(
                        type="numpy", 
                        label="วางรูป (Ctrl+V) หรือคลิกเพื่อเลือกไฟล์",
                        sources=["upload", "clipboard"],
                        height=400
                    )
                    btn_upload = gr.Button("🔍 วิเคราะห์รูปอัปโหลด", variant="primary")

                # Tab 2: กล้องถ่ายรูป
                with gr.TabItem("📸 ถ่ายรูปจากกล้อง"):
                    image_cam = gr.Image(
                        type="numpy",
                        label="คลิกที่รูปกล้องเพื่อถ่ายภาพ",
                        sources=["webcam"], # เปิดโหมดกล้อง
                        height=400
                    )
                    btn_cam = gr.Button("📸 วิเคราะห์รูปถ่าย", variant="primary")

        # --- คอลัมน์ขวา: ส่วนแสดงผล (ใช้ร่วมกัน) ---
        with gr.Column(scale=1):
            label_output = gr.Label(num_top_classes=4, label="📊 ผลการวิเคราะห์")
            advice_output = gr.HTML(label="💡 คำแนะนำ")

    # --- เชื่อมปุ่มเข้ากับฟังก์ชัน ---
    # ปุ่มของ Tab อัปโหลด
    btn_upload.click(fn=classify_waste, inputs=image_upload, outputs=[label_output, advice_output])
    
    # ปุ่มของ Tab กล้อง
    btn_cam.click(fn=classify_waste, inputs=image_cam, outputs=[label_output, advice_output])

print("🌐 กำลังเปิดเว็บ... (รองรับทั้ง Upload และ Webcam)")
demo.launch(share=True)