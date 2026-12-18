# Business Requirements Document (BRD)
## โครงการ: Toxic Office - AI Content Generation & Social Auto-Post Automation Hub

---

### ข้อมูลเอกสาร (Document Metadata)
- **ชื่อโครงการ:** Toxic Office Automation System
- **เวอร์ชัน:** 1.0 (Draft for Architecture & Development)
- **เป้าหมายการติดตั้ง (Target Deployment):** Google Cloud Run (Containerized Web Service & Background Worker)
- **Git Repository:** [https://github.com/ednakrabgit/toxic.office](https://github.com/ednakrabgit/toxic.office)
- **สถานะ:** ร่างข้อกำหนดทางธุรกิจและสถาปัตยกรรมระบบ (Ready for Review)

---

## 1. บทสรุปผู้บริหารและที่มาของโครงการ (Executive Summary)

เพจและช่องคอนเทนต์ **"Toxic Office"** มีเป้าหมายในการผลิตคอนเทนต์แนวตลกร้าย เสียดสีชีวิตการทำงาน ปัญหาออฟฟิศ และมนุษย์ออฟฟิศ ผ่านภาพการ์ตูนแก๊ก (Meme / Webtoon Strip) และวิดีโอคลิปสั้น (Shorts / Reels / TikTok) อย่างต่อเนื่องสม่ำเสมอ

เพื่อลดภาระงานของทีมครีเอเตอร์และแอดมิน จึงจำเป็นต้องพัฒนาระบบเว็บแอปพลิเคชันส่วนกลาง (Admin Portal) สำหรับ:
1. บริหารจัดการไอเดีย คลัง Prompt และข้อมูลตัวละครที่มีเอกลักษณ์คงที่ (Character Consistency)
2. สั่ง Generate ภาพการ์ตูนและวิดีโอสั้นด้วย AI พร้อมระบบคลังเก็บผลงานและประวัติการสร้าง
3. ระบบเผยแพร่ (Auto-Post) ไปยังโซเชียลมีเดียชั้นนำ (Facebook Page, Instagram, TikTok) แบบเลือกหลายช่องทางได้พร้อมกัน (Multi-selection)
4. ทำงานบนคลาวด์แบบ Serverless ผ่าน **Google Cloud Run** ที่ประหยัดค่าใช้จ่าย ปรับขยายขนาดได้ตามปริมาณงาน (Auto-scaling)

---

## 2. วัตถุประสงค์และตัวชี้วัดความสำเร็จ (Project Objectives & KPIs)

| วัตถุประสงค์หลัก | ตัวชี้วัดความสำเร็จ (KPIs) |
|---|---|
| 1. ร่นระยะเวลาการผลิตคอนเทนต์ | ลดเวลาสร้างภาพและวิดีโอจากเฉลี่ย 1-2 ชั่วโมง เหลือไม่เกิน 5-10 นาทีต่อคอนเทนต์ |
| 2. รักษาเอกลักษณ์ของตัวละคร (Consistency) | ภาพตัวละครที่สร้างซ้ำจาก AI คงอัตลักษณ์เดิม (ใบหน้า/ชุด/บุคลิก) ได้มากกว่า 85-90% |
| 3. ลดความผิดพลาดและขั้นตอนการโพสต์ | โพสต์ได้พร้อมกัน 3 แพลตฟอร์ม (FB/IG/TikTok) ในคลิกเดียว |
| 4. รองรับการทำงานร่วมกันของแอดมิน | รองรับ Multi-admin พร้อมระบบสิทธิ์ และบันทึกประวัติการทำงาน (Audit Trail) |

---

## 3. ผู้ใช้งานระบบและบทบาท (User Roles & Permissions)

ระบบต้องมีระบบความปลอดภัยและแยกบทบาทผู้ใช้ (RBAC: Role-Based Access Control):

```mermaid
graph TD
    SuperAdmin[Super Admin / เจ้าของระบบ] -->|จัดการทุกอย่าง + ตั้งค่า API & สมาชิก| System[Toxic Office Platform]
    ContentAdmin[Content Creator / Admin] -->|สร้าง Prompt, Gen ภาพ/คลิป, สั่งโพสต์| System
    ReviewerAdmin[Reviewer / Approver] -->|ตรวจความถูกต้อง QC ภาพ/คลิป ก่อนยิงโพสต์| System
```

1. **Super Admin:** จัดการบัญชีผู้ดูแล (สร้าง/แก้ไข/ระงับแอดมิน), ตั้งค่าการเชื่อมต่อ API โซเชียล, ควบคุมงบประมาณ API (Token / Credits), ดู Log ระบบ
2. **Content Admin:** บันทึกไอเดียคอนเทนต์, บริหารจัดการตัวละคร, ออกแบบ Prompt, สั่ง AI Generate ภาพ/วิดีโอ, จัดคิวโพสต์
3. **Reviewer / Approver (แนะนำเพิ่มเติม):** ตรวจสอบภาพ ข้อความ แคปชัน และอนุมัติการโพสต์ เพื่อป้องกันข้อผิดพลาดทางด้านลิขสิทธิ์หรือนโยบายแพลตฟอร์ม

---

## 4. ขอบเขตของงานและข้อกำหนดเชิงฟังก์ชัน (Functional Requirements)

### 4.1 ระบบจัดการผู้ใช้งานและความปลอดภัย (Authentication & User Management)
- **FR-1.1:** หน้า Login สำหรับผู้ดูแลระบบ เข้าใช้งานด้วย Username/Email + Password
- **FR-1.2:** รองรับการมี Admin ได้หลายคน (Multi-admin) แต่ละคนมีโปรไฟล์ส่วนตัว
- **FR-1.3:** ระบบรหัสผ่านที่ปลอดภัย (Bcrypt Hash, กำหนดความยาวขั้นต่ำ)
- **FR-1.4:** ระบบ Session / JWT พร้อมการตัดสิทธิ์อัตโนมัติเมื่อหมดอายุ (Session Timeout)
- **FR-1.5 (แนะนำ):** รองรับ 2FA (Two-Factor Authentication ผ่าน Authenticator App หรือ OTP) เพื่อความปลอดภัยสูงสุด

### 4.2 ระบบบริหารจัดการตัวละคร (Character Management)
เพื่อแก้ปัญหาภาพตัวละคร AI หน้าเปลี่ยนทุกครั้งที่ Gen ระบบต้องมีโมดูลเก็บ Character Bible:
- **FR-2.1:** สร้าง/แก้ไข/ลบโปรไฟล์ตัวละครออฟฟิศ (เช่น "หัวหน้าเผด็จการ", "เด็ก Gen Z ปากแซ่บ", "HR สายจับผิด", "โปรแกรมเมอร์ขอบตาดำ")
- **FR-2.2:** แต่ละตัวละครประกอบด้วย:
  - ชื่อตัวละครและบทบาท (Name & Office Role)
  - คำบรรยายลักษณะนิสัย (Personality & Archetype)
  - **Fixed Prompt / Master Prompt:** Prompt อธิบายหน้าตา ทรงผม เสื้อผ้า สไตล์การวาดเฉพาะตัว
  - **Reference Images / Seed Images:** รูปภาพอ้างอิงของตัวละครหลายมุมมอง (หน้าตรง, ด้านข้าง, สีหน้าต่างๆ) สำหรับใช้เป็น Image-to-Image / ControlNet / LoRA อ้างอิง
  - **Voice Profile ID (แนะนำ):** รหัสเสียงสังเคราะห์ (TTS Voice ID) สำหรับนำไปทำเสียงพากย์ในคลิปสั้น
- **FR-2.3:** ระบบเลือกตัวละครไปประกอบใน Content Builder ได้ทันที (Single or Multiple Characters in one scene)

### 4.3 ระบบจัดการเนื้อหาและคลัง Prompt (Content & Idea Vault)
- **FR-3.1:** ระบบบันทึกไอเดียคอนเทนต์ออฟฟิศ (บันทึกหัวข้อ, เหตุการณ์ Toxic ในที่ทำงาน, มุกตลก)
- **FR-3.2:** ระบบสร้าง Prompt Builder:
  - ช่องใส่ Scenario / สถานการณ์ (เช่น "โดนตามงานตอน 23:00 น. วันเสาร์")
  - ระบบ Tag หมวดหมู่ (เช่น #การเมืองในออฟฟิศ #เด็กจบใหม่ #ประชุมที่ไร้ประโยชน์ #เงินเดือน)
  - ตัวเลือกสไตล์ภาพ (เช่น Webtoon Strip, 90s Retro Anime, 3D Pixar Style, Meme Cartoon)
  - Dynamic Variable Injection: ระบบดึง Master Prompt ของตัวละครที่เลือกมาต่อกับ Scenario อัตโนมัติ
- **FR-3.3:** มีช่องเก็บแคปชัน (Caption) สำหรับ Facebook, IG, TikTok แยกกัน พร้อมชุด Hashtag ที่บันทึกไว้ล่วงหน้า (Preset Hashtags)

### 4.4 ระบบ AI Generation (Images & Short Video Clips)
- **FR-4.1:** **Image Generation Engine:**
  - รองรับการเชื่อมต่อกับ AI API ชั้นนำ (เช่น Gemini Imagen 3, Stable Diffusion XL / ComfyUI API, Midjourney API, หรือ Flux.1)
  - สามารถระบุสัดส่วนภาพได้: 1:1 (Square สำหรับ FB/IG Feed), 4:5 (Portrait), 9:16 (Story/Reels/TikTok)
  - โหมด Gen ทีละรูป หรือ Gen เป็นชุดภาพการ์ตูนช่อง (Multi-panel Comic Strip 2-4 ช่อง)
- **FR-4.2:** **Video Clip Generation Engine:**
  - รองรับ Text-to-Video หรือ Image-to-Video (นำภาพที่ Gen มาขยับอนิเมชันผ่าน Luma / Runway / Kling / Haiper หรือ Gemini Omni)
  - รองรับการนำเข้าเสียงบรรยาย (TTS Text-to-Speech ภาษาไทย) + Auto Lip-sync
  - ความยาววิดีโอ 5-15 วินาที สัดส่วน 9:16 แนวตั้ง
- **FR-4.3:** **Generation History & Status Tracking:**
  - สถานะคอนเทนต์ชัดเจน:
    - `Draft` (ร่างไอเดีย)
    - `Queued / Generating` (กำลังประมวลผล)
    - `Generated` (มีผลลัพธ์แล้วอย่างน้อย 1 รายการ)
    - `Approved` (ตรวจสอบแล้ว พร้อมเผยแพร่)
    - `Posted` (เผยแพร่แล้ว)
    - `Failed` (การ Gen หรือโพสต์ล้มเหลว พร้อม Error Log)
  - **Re-generate & Iteration:** สามารถสั่ง Gen ซ้ำได้หลายครั้งจาก Prompt เดิม โดยระบบไม่ทับรูปเก่า แต่จะเก็บเป็น Version History (v1, v2, v3...) ให้แอดมินเลือกรูป/คลิปที่ดีที่สุด
  - แอดมินสามารถกด Favorite / Select ผลงานชิ้นที่ต้องการใช้จริงได้

### 4.5 ระบบเผยแพร่เนื้อหาโซเชียลมีเดียอัตโนมัติ (Multi-Platform Auto-Posting)
ตามโจทย์ที่ระบุ: *“ระบบ post facebook / IG / TikTok อัตโนมัติ โดยเป็น multi selection โดยต้องเปิด และ login หน้า facebook / IG / TikTok ไว้รอ”*

ระบบออกแบบรองรับ 2 สถาปัตยกรรม (Hybrid Approach):

#### สถาปัตยกรรมโพสต์แบบที่ 1: Local Session / Browser Automation (ตรงตามโจทย์)
- **หลักการทำงาน:** ใช้กรณีที่แอดมินเปิดเบราว์เซอร์และ Login บัญชี Facebook, IG, TikTok ค้างไว้บนเครื่องคอมพิวเตอร์ของแอดมิน
- **กลไกการเชื่อมต่อ:**
  - มี **Toxic Office Browser Companion (Chrome Extension)** หรือ **Local Helper Agent (Playwright/Puppeteer)** รันอยู่ที่เครื่องของแอดมิน
  - เมื่อแอดมินกดปุ่ม "Post Now" หรือเลือกหลายแพลตฟอร์ม (Checkbox: [x] FB [x] IG [x] TikTok) จากเว็บแอป Cloud Run ตัวระบบจะส่ง Payload (รูป/วิดีโอ + แคปชัน) มายัง Extension/Helper ที่รันอยู่กับ Session จริง
  - Helper จะควบคุมหน้าต่างเบราว์เซอร์ที่เปิดค้างไว้เพื่อกรอกรูปและแคปชันแล้วกดยืนยันโพสต์
  - **ข้อดี:** ไม่ต้องขอ App Review จาก Meta/TikTok ที่ยุ่งยาก ไม่เสี่ยงต่อปัญหา API App Permissions ระงับการใช้งาน
  - **ข้อควรระวัง:** หน้าเว็บของแต่ละแพลตฟอร์มอาจเปลี่ยน UI DOM ได้ตลอดเวลา ต้องมีการบำรุงรักษา Script

#### สถาปัตยกรรมโพสต์แบบที่ 2: Official REST API (ทางเลือกแนะนำเพื่อความเสถียร 100%)
- **Facebook / Instagram:** ผ่าน Meta Graph API (Pages API + Instagram Content Publishing API)
- **TikTok:** ผ่าน TikTok Content Posting API
- **ข้อดี:** ทำงานอัตโนมัติบน Cloud Run ตลอด 24/7 ตั้งเวลาโพสต์ล่วงหน้าได้โดยแอดมินไม่ต้องเปิดคอมพิวเตอร์ทิ้งไว้

---

## 5. สถาปัตยกรรมระบบและโครงสร้างพื้นฐานบน Cloud Run (System Architecture)

```mermaid
flowchart TB
    subgraph ClientLayer["Admin Client Layer"]
        Browser["Admin Web UI (Next.js / Tailwind)"]
        LocalHelper["Local Browser Helper / Extension (Logged-in FB/IG/TikTok Session)"]
    end

    subgraph GoogleCloud["Google Cloud Platform (GCP)"]
        subgraph CloudRunCluster["Cloud Run (Serverless)"]
            AppServer["Toxic Office Web App (Next.js / Fastify Container)"]
            Worker["Async Worker (Video/Image Processing & Tasks)"]
        end

        CloudTasks["Cloud Tasks / PubSub (Generation & Post Queues)"]
        CloudSQL[("Cloud SQL (PostgreSQL) - Metadata & Prompts")]
        CloudStorage[("Google Cloud Storage (GCS) - Images & Videos")]
        SecretManager["Secret Manager (API Keys, JWT Secrets)"]
    end

    subgraph ExternalAI["External AI Services"]
        GeminiAPI["Gemini API (Imagen 3 / Text Prompts)"]
        VideoGenAPI["Video AI (Runway / Kling / Luma / Haiper)"]
        TTS["Thai TTS (ElevenLabs / Edge-TTS)"]
    end

    subgraph SocialMedia["Social Platforms"]
        FB["Facebook Page"]
        IG["Instagram"]
        TT["TikTok"]
    end

    Browser -->|HTTPS| AppServer
    AppServer --> CloudTasks
    CloudTasks --> Worker
    Worker --> GeminiAPI & VideoGenAPI & TTS
    Worker --> CloudStorage
    AppServer --> CloudSQL
    Worker --> CloudSQL
    AppServer --> SecretManager

    AppServer -.->|Payload via WebSocket / Local HTTP| LocalHelper
    LocalHelper -->|Auto-fill & Submit with User Session| FB & IG & TT
    Worker -.->|Optional Official API Scheduled Post| FB & IG & TT
```

### องค์ประกอบทางเทคนิคที่แนะนำ (Recommended Tech Stack)
1. **Frontend & Backend API:** Next.js 14/15 (TypeScript) หรือ Next.js UI + Python FastAPI (เหมาะสำหรับการต่อท่อ AI, จัดการภาพ และวิดีโอ)
2. **Database:** PostgreSQL (Cloud SQL) พร้อม Prisma หรือ Drizzle ORM
3. **Queue / Background Jobs:** Google Cloud Tasks หรือ Redis (Cloud Memorystore) สำหรับจัดการคิวงาน Gen ภาพ/วิดีโอที่ต้องใช้เวลาประมวลผล 30-120 วินาที
4. **File Storage:** Google Cloud Storage (GCS) เก็บรวบรวมรูปภาพต้นฉบับ รูปตัวละคร และคลิปวิดีโอที่เรนเดอร์เสร็จแล้ว
5. **Containerization & Deployment:** Docker Container Deploy ขึ้น Google Cloud Run (รองรับ Scale-to-zero เพื่อประหยัดงบ และขยายตัวอัตโนมัติ)

---

## 6. โครงสร้างฐานข้อมูลเบื้องต้น (Data Model Design)

```mermaid
erDiagram
    USERS ||--o{ CONTENTS : creates
    CHARACTERS ||--o{ CONTENT_CHARACTERS : includes
    CONTENTS ||--o{ CONTENT_CHARACTERS : has
    CONTENTS ||--o{ GENERATIONS : produces
    GENERATIONS ||--o{ POST_LOGS : published_in

    USERS {
        uuid id PK
        string email
        string password_hash
        string name
        enum role "SUPER_ADMIN, ADMIN"
        datetime created_at
    }

    CHARACTERS {
        uuid id PK
        string name
        string role_title
        text bio
        text fixed_master_prompt
        json reference_image_urls
        string default_voice_id
        datetime created_at
    }

    CONTENTS {
        uuid id PK
        string title
        text raw_idea
        text final_prompt
        text fb_caption
        text ig_caption
        text tiktok_caption
        json tags
        enum status "DRAFT, GENERATED, APPROVED, POSTED"
        uuid created_by FK
        datetime created_at
    }

    GENERATIONS {
        uuid id PK
        uuid content_id FK
        enum media_type "IMAGE, COMIC_STRIP, VIDEO_CLIP"
        text prompt_used
        string media_url
        string thumbnail_url
        boolean is_selected
        json ai_metadata
        datetime created_at
    }

    POST_LOGS {
        uuid id PK
        uuid generation_id FK
        enum platform "FACEBOOK, INSTAGRAM, TIKTOK"
        enum post_method "LOCAL_SESSION_AUTOMATION, OFFICIAL_API"
        enum status "PENDING, SUCCESS, FAILED"
        text post_url
        text error_message
        datetime posted_at
    }
```

---

## 7. ฟังก์ชันเพิ่มเติมที่ระบบควรมีอย่างยิ่ง (Critical Recommended Features)

เพื่อให้ระบบ Toxic Office ใช้งานได้จริงอย่างมืออาชีพ ป้องกันปัญหา และสร้างยอดวิวได้สูงสุด แนะนำให้มีฟังก์ชันดังต่อไปนี้:

### 1. Watermark & Branding Template Overlay (การใส่ลายน้ำและกรอบข้อความอัตโนมัติ)
- โพสต์แก๊กออฟฟิศจำเป็นต้องมีหัวมุก (Headline Bar ด้านบน เช่น *"เมื่อหัวหน้าบอกว่า: ขอแก้นิดเดียว"* หรือ *"สภาพตอนตื่นมาทำงานวันจันทร์"*)
- ระบบควรมีโมดูลนำรูปที่ Gen ได้มาใส่กรอบข้อความด้านบน ใส่โลโก้เพจ Toxic Office และลายน้ำลิขสิทธิ์อัตโนมัติผ่าน Canvas / FFmpeg ก่อนนำไปโพสต์

### 2. Auto Text-to-Speech (TTS) เสียงพากย์การ์ตูนภาษาไทย
- สำหรับคลิป TikTok / Reels การมีเสียงพากย์ตลกร้ายหรือเสียงมีมภาษาไทยทำให้คอนเทนต์ไวรัลได้ง่ายขึ้น
- เชื่อมต่อเสียงพากย์ไทย (เช่น Edge-TTS ภาษาไทย หรือ ElevenLabs) สำหรับสร้างเสียงพากย์บทสนทนาของตัวละครตามสคริปต์

### 3. AI Cost & Token Usage Tracking (ระบบควบคุมงบประมาณค่า AI)
- ติดตามจำนวนการ Gen ภาพและวิดีโอของแต่ละคน และคำนวณต้นทุนต่อเดือน
- มีการจำกัดโควตา (Rate Limit / Daily Cap) เพื่อป้องกันไม่ให้เกิดค่าใช้จ่าย API พุ่งสูงเกินความจำเป็น

### 4. Content Calendar & Scheduling (ปฏิทินวางแผนคอนเทนต์)
- มุมมองปฏิทิน (Calendar View) แสดงคอนเทนต์ประจำวัน/สัปดาห์
- ตั้งเวลาโพสต์ล่วงหน้า (เช่น โพสต์ตอน 08:30 น. ก่อนเข้างาน, 12:00 น. พักเที่ยง, 17:59 น. ก่อนเลิกงาน ซึ่งเป็นช่วงพีคของกลุ่มคนทำงานออฟฟิศ)

### 5. Content Approval Workflow (ขั้นตอนการตรวจทานก่อนเผยแพร่)
- สถานะ "Pending Review" เพื่อให้หัวหน้าทีมหรือ Super Admin กดอนุมัติก่อนยิงโพสต์ขึ้นเพจจริง เพื่อป้องกันคำหยาบคายรุนแรง หรือภาพที่ไม่เหมาะสมตามนโยบาย Meta/TikTok

### 6. Analytics & Performance Tracking (ดึงสถิติยอด Engagement กลับมาเรียนรู้)
- บันทึกยอด Like, Share, View ของแต่ละโพสต์ เพื่อให้ระบบเรียนรู้ว่ามุกสไตล์ไหน ตัวละครไหน หรือ Prompt แบบไหนที่คนดูชอบมากที่สุด

---

## 8. แผนการพัฒนาและขั้นตอนถัดไป (Implementation Roadmap)

| เฟส (Phase) | รายละเอียดการพัฒนา | ระยะเวลาโดยประมาณ |
|---|---|---|
| **Phase 1: Foundation & Core** | - ติดตั้ง Database & Next.js บน Cloud Run<br>- ระบบ User Login & Multi-Admin<br>- โมดูลจัดการตัวละคร (Characters) & คลังไอเดีย/Prompt | 1 - 2 สัปดาห์ |
| **Phase 2: AI Generation Engine** | - พัฒนาระบบเชื่อมต่อ Image & Video AI APIs<br>- ระบบคิวประมวลผล (Cloud Tasks)<br>- หน้าจอ Preview, Version History, เลือกผลงานชิ้นที่ถูกใจ | 2 สัปดาห์ |
| **Phase 3: Multi-Posting Engine** | - พัฒนา Local Session Companion (Extension/Helper) สำหรับเปิดโพสต์บนหน้าจอ FB/IG/TikTok<br>- ระบบบันทึก Log การโพสต์และสถานะ | 1 - 2 สัปดาห์ |
| **Phase 4: Template & Polish** | - ระบบใส่หัวข้อมีม/ลายน้ำเพจ (Overlay Editor)<br>- ระบบใส่เสียงพากย์ TTS<br>- Hardening ระบบความปลอดภัยและ CI/CD ขึ้น Cloud Run | 1 สัปดาห์ |
