# Toxic Office - AI Content Generation & Social Auto-Post Hub

ระบบบริหารจัดการคอนเทนต์ AI และเผยแพร่อัตโนมัติสำหรับเพจและช่องคอนเทนต์ **"Toxic Office"** (เสียดสีชีวิตการทำงาน มนุษย์ออฟฟิศ และวัฒนธรรมองค์กร)

---

## 📌 สารบัญไฟล์เอกสารในโปรเจกต์ (Repository Contents)

| ไฟล์ / โฟลเดอร์ | รูปแบบ | คำอธิบาย |
|---|---|---|
| **[BRD_Toxic_Office_Automation_System.docx](./BRD_Toxic_Office_Automation_System.docx)** | Word (`.docx`) | เอกสาร Business Requirements Document (BRD) ฉบับสมบูรณ์ พร้อมจัดหน้า ตาราง และดีไซน์ทางการ |
| **[BRD_Toxic_Office_Automation_System.md](./BRD_Toxic_Office_Automation_System.md)** | Markdown (`.md`) | เอกสาร BRD ฉบับ Markdown อ่านง่ายบน GitHub ครอบคลุมความต้องการเชิงระบบและสถาปัตยกรรม |
| **[PROMPTS_TEMPLATES.md](./PROMPTS_TEMPLATES.md)** | Markdown (`.md`) | คลัง Master Prompts ตัวละครหลัก 5 คาแรกเตอร์, สูตรคำนวณ Prompt แก๊กการ์ตูน, สคริปต์คลิปสั้น TikTok/Reels และแคปชัน |
| **[generate_brd_word.py](./generate_brd_word.py)** | Python Script | สคริปต์ Python สำหรับ Generate เอกสาร BRD Word อัตโนมัติ |
| **[main.txt](./main.txt)** | Text (`.txt`) | บันทึกความต้องการเริ่มต้นของระบบ |

---

## 🚀 สรุปภาพรวมของระบบ (System Overview)

1. **Authentication & Multi-Admin:**
   - ระบบ Login แยกสิทธิ์ผู้ดูแลระบบ (Super Admin, Content Creator, Approver)
2. **Character Consistency Vault:**
   - ล็อกอัตลักษณ์ตัวละครการ์ตูนออฟฟิศ (บอสสมชาย, น้องมายด์ Gen Z, พี่ก้อย HR, ไอ้บอย Dev, พี่กอล์ฟ) ผ่าน Master Prompts และ Reference Image Seeds
3. **Content & Prompt Studio:**
   - คลังไอเดีย บันทึกมุกตลก และระบบประกอบ Prompt อัตโนมัติ
4. **AI Generation Engine (Images & Short Video Clips):**
   - สร้างภาพการ์ตูนแก๊กและการ์ตูนช่อง (1:1, 4:5, 9:16)
   - สร้างคลิปสั้นวิดีโอแนวตั้ง (TikTok / Reels) พร้อมเสียงพากย์การ์ตูนไทย (TTS)
   - บันทึกประวัติเวอร์ชัน (v1, v2, ...) และติดตามสถานะ (`Draft`, `Generated`, `Approved`, `Posted`)
5. **Multi-Platform Auto-Posting:**
   - โพสต์พร้อมกันหลายแพลตฟอร์ม (Facebook Page, Instagram, TikTok)
   - รองรับทั้ง Local Session Automation (เปิดหน้าเว็บและล็อกอินค้างไว้) และ Official API
6. **Deployment Target:**
   - ติดตั้งบน **Google Cloud Run** สถาปัตยกรรม Serverless พร้อม Cloud Tasks, Cloud SQL (PostgreSQL), และ Google Cloud Storage (GCS)
