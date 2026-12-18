# คลังชุด Prompt สำหรับระบบ "Toxic Office" (Master Prompt Templates)

เอกสารนี้รวบรวม Prompt มาตรฐานและโครงสร้างที่ออกแบบมาโดยเฉพาะสำหรับเพจแนว **"Toxic Office" (เสียดสีชีวิตการทำงาน มนุษย์ออฟฟิศ และงานแก๊กการ์ตูน/คลิปสั้น)** เพื่อนำไปใส่ในระบบจัดการตัวละครและระบบ AI Generation

---

## 1. Master Prompts สำหรับกำหนดตัวละครคงที่ (Character Consistency Prompts)

เคล็ดลับสำหรับระบบ: นำ Master Prompt ของแต่ละตัวละครไปบันทึกไว้ในฐานข้อมูลตัวละคร เมื่อผู้ใช้เลือกตัวละครไหน ระบบจะดึงข้อความนี้ไปประกอบเป็น Prefix ของ Prompt หลักเสมอ

### 1.1 ตัวละครที่ 1: "บอสสมชาย" (The Toxic Boomer Boss)
- **บทบาท:** ผู้จัดการวัยใกล้เกษียณ ชอบตามงานนอกเวลา ชอบเรียกประชุมตอน 17:55 น. ปากหวานแต่หักโบนัส
- **Master Prompt:**
```text
Character Name: Boss Somchai. A 52-year-old toxic male office department manager, slightly balding hair with gray streaks, round potbelly belly, wearing a wrinkle-free cream short-sleeve button-down shirt with a loosened striped tie and shiny vintage leather watch. Facial expression: smug, condescending smile, squinting judgmental eyes, holding a white ceramic coffee mug with the text "WORK HARD". Stylized modern webtoon cartoon aesthetic, bold outlines, expressive comedy caricature style, consistent character design.
```

### 1.2 ตัวละครที่ 2: "น้องมายด์" (Gen Z Intern / Rookie)
- **บทบาท:** เด็กฝึกงาน Gen Z ไม่ยอมรับโอที ลางานผ่านไลน์ ตอบแชตด้วยสติกเกอร์ ใส่หูฟังตัดเสียงรบกวนตลอดเวลา
- **Master Prompt:**
```text
Character Name: Mind. A 22-year-old female Gen Z office intern, trendy pastel hair bob haircut with subtle purple highlights, wearing oversized neutral beige blazer over a graphic crop t-shirt, cute lanyard with office badge, oversized wireless noise-cancelling headphones resting around her neck. Facial expression: completely unbothered, deadpan side-eye expression, staring blankly while scrolling a smartphone. Modern manhwa webtoon cartoon style, clean line art, vibrant pastel tones.
```

### 1.3 ตัวละครที่ 3: "พี่ก้อย" (HR จับผิด & สายสืบออฟฟิศ)
- **บทบาท:** HR สาวผู้จับจ้องเวลาสแกนนิ้ว 08:30:01 น. แต่อีเมลเรื่องปรับเงินเดือนไม่เคยตอบ
- **Master Prompt:**
```text
Character Name: Koi. A 38-year-old female human resources officer, cat-eye red-rimmed glasses resting on the bridge of her nose, neat high bun hairstyle, wearing a formal navy blazer with a bright patterned silk scarf. Facial expression: ultra-suspicious sharp glare, holding a clipboard with a digital stopwatch and pen ready to take notes. Stylized comic book satire aesthetic, crisp line work, dramatic shadows.
```

### 1.4 ตัวละครที่ 4: "ไอ้บอย" (The Burnout Senior Programmer / IT)
- **บทบาท:** แบกทั้งระบบของบริษัท ทำงานข้ามคืน ขอบตาดำสนิท ชีวิตขับเคลื่อนด้วยกาแฟดริปและเอเนอร์จี้ดริงก์
- **Master Prompt:**
```text
Character Name: Boy. A 29-year-old male senior software developer, messy disheveled dark hair, extreme dark purple circles under his bloodshot tired eyes, wearing a faded black hoodie with nerd code print, stubble on chin, clutching an oversized thermos tumbler of black coffee. Facial expression: completely exhausted, vacant thousand-yard stare, pale skin. Satirical comic strip style, dynamic cartoon caricature.
```

### 1.5 ตัวละครที่ 5: "พี่กอล์ฟ" (Middle Management เดอะแบก)
- **บทบาท:** หัวหน้าทีมระดับกลาง โดนทั้งข้างบนกดดันและข้างล่างไม่ฟัง นั่งถอนหายใจวันละ 500 รอบ
- **Master Prompt:**
```text
Character Name: Golf. A 34-year-old male team lead, worn-out light blue polo shirt, lanyard hanging, thinning hairline from stress, holding two smartphones simultaneously ringing with LINE app notifications, rubbing his temples in despair. Expressive comedic cartoon illustration style, clean vibrant colors.
```

---

## 2. สูตรโครงสร้าง Prompt สร้างภาพแก๊กการ์ตูน (Comic & Gag Scene Prompt Formula)

### โครงสร้างมาตรฐาน (Formula):
`[Art Style Preset] + [Character Master Prompt] + [Office Scenario & Action] + [Facial & Body Comedy] + [Background Environment Details] + [Lighting & Composition] + [Aspect Ratio]`

### ตัวอย่างสถานการณ์ยอดฮิต (Ready-to-use Scenarios)

#### ฉากที่ 1: "บรีฟงานด่วนตอน 17:59 น."
```text
Modern Korean webtoon comic strip style. [Insert Boss Somchai], standing over the desk of [Insert Boy developer], slamming down a thick folder marked "URGENT ISSUE". Boss Somchai has an evil wide grin saying "quick 5-minute task before you go home!". Digital wall clock behind shows 17:59 PM glowing brightly. Office workers in background are already sneaking out with backpacks. Dramatic comic lighting, speed lines for comedic tension, funny exaggerated expressions, high detail, 1:1 square aspect ratio. --ar 1:1
```

#### ฉากที่ 2: "ประชุมออนไลน์เปิดกล้อง แต่ชุดข้างล่างเป็นบ็อกเซอร์"
```text
Funny satirical 2D office cartoon. [Insert Golf Team Lead] sitting in his bedroom doing a Zoom video conference call. Upper half of his body looks formal in suit and tie, looking professional into the laptop webcam. Lower half shows colorful floral pajama shorts and bare hairy legs with flip flops. A cat is knocking over a cup of iced coffee on the floor. Humorous contrast, wide angle shot, expressive caricature, vibrant digital illustration. --ar 4:5
```

#### ฉากที่ 3: "เมื่อถามเรื่องโบนัสปลายปีกับ HR"
```text
Satirical comic illustration. In a sterile corporate meeting room, [Insert Koi HR] sitting with folded arms and a cold sweet smile pointing at a whiteboard showing a pie chart that says "Company Family Spirits: 100%, Cash Bonus: 0%". Across the table, [Insert Boy developer] and other employees have shocked, soulless ghost-like expressions. Funny speech bubble aesthetic, clear lines, high readability. --ar 1:1
```

---

## 3. สคริปต์วิดีโอคลิปสั้น + Video Gen Prompts (TikTok / Reels / Shorts)

คลิปสั้นต้องอาศัยโครงสร้าง **Hook (3 วิแรก) -> ขยี้ปัญหา (10 วิ) -> จังหวะโบ๊ะบ๊ะ/หักมุม (5 วิ) -> Call to Action (3 วิ)**

### 3.1 สคริปต์ที่ 1: "กฎเหล็ก 3 ข้อที่ไม่มีในสัญญาจ้าง (แต่วัฒนธรรมองค์กรบังคับทำ)"
- **ความยาว:** 20-25 วินาที
- **สัดส่วน:** 9:16 (แนวตั้ง)
- **สคริปต์เสียงพากย์ (TTS Script):**
  - **(0-3s Hook):** *"3 สิ่งที่ HR ไม่เคยบอกคุณตอนเซ็นสัญญา... แต่เข้ามาแล้วเจอทุกคน!"* (เสียงน้องมายด์ กวนๆ)
  - **(4-9s ข้อ 1):** *"ข้อแรก... เวลาเลิกงาน 18:00 แปลว่า 'เพิ่งเริ่มประชุมทีม' ใครลุกก่อน ถือว่าไร้ Passion!"*
  - **(10-15s ข้อ 2):** *"ข้อสอง... 'อยู่กันแบบครอบครัว' แปลว่า มีปัญหาอะไรให้ปรึกษากันในใจ เพราะไม่มีเงินเดือนโอทีให้จ้า!"*
  - **(16-21s ข้อ 3 Punchline):** *"และข้อสุดท้าย... ปุ่มกดสแกนนิ้วเข้างาน เร็วกว่านาฬิกาดาราศาสตร์เสมอ! 8 โมงครึ่งกับ 1 วิ คือสายไปแล้วค่ะพี่!"*
  - **(22-25s Outro):** *"ใครโดนข้อไหนบ้าง เมนต์ระบายใต้คลิป แล้วแท็กเพื่อนร่วมชะตากรรมด่วน!"*

- **AI Video Generation Prompt (สำหรับ Runway / Kling / Luma / Haiper):**
```text
Vertical 9:16 animated comic book style video. Scene starts with a close-up of a young Gen Z female intern wearing headphones rolling her eyes sarcastically, then quick dynamic whip pan transition to an angry older boss slamming a table in an office meeting room while pointing at a wall clock. Smooth character animation, humorous expressive movements, vibrant lighting, modern 2D cartoon motion style. --ar 9:16
```

---

### 3.2 สคริปต์ที่ 2: "เมื่อเด็ก Gen Z ลาพักร้อนวันศุกร์"
- **ความยาว:** 15 วินาที
- **สัดส่วน:** 9:16 (แนวตั้ง)
- **สคริปต์เสียงพากย์ (TTS Script):**
  - **(0-3s):** *(เสียงโทรศัพท์สั่น บอสสมชายโทรมา)* *"น้องมายด์ งานด่วนมาก เข้ามาออฟฟิศแป๊บนึงได้มั้ย?"*
  - **(4-10s):** *(เสียงคลื่นทะเล เสียงลมชิลล์ๆ)* *"อ๋อ ขอโทษนะคะหัวหน้า มายด์ติดสัมมนาเรื่อง 'การค้นหาจิตวิญญาณแห่งการไม่ทำงาน' อยู่ที่กระบี่ค่ะ สัญญาณไม่ค่อยมีเลยยย"*
  - **(11-15s):** *(เสียงตัดสาย ตู๊ดๆๆ บอสสมชายอ้าปากค้าง ไฟลุกหัว)* *"แคปชัน: อย่าปล่อยให้ความเกรงใจ พรากวันลาพักร้อนของเราไป"*

- **AI Video Generation Prompt:**
```text
Split screen vertical 9:16 comic animation. Left side: An older angry office manager sweating and holding a phone in a messy office. Right side: A chilled Gen Z girl with sunglasses and coconut drink on a tropical beach holding her phone with a peaceful smile. Comic book motion, smooth dynamic character reactions, funny contrast. --ar 9:16
```

---

## 4. ตัวอย่างการเขียนแคปชันโพสต์อัตโนมัติ (Automated Captions & Hashtags)

ระบบสามารถทำ Template แคปชันสำหรับแต่ละแพลตฟอร์ม เพื่อนำไป Auto-fill ตอนโพสต์:

### Facebook Caption Template
```text
[หัวข้อ]: เมื่อเจ้านายบอกว่า "ขอแก้นิดเดียว ไม่เกิน 5 นาทีเสร็จ"...
.
ตัดภาพมาอีกที ตี 1 ยังนั่งแก้ Font อยู่เลยจ้าาา 🥲
ใครเคยโดนคำว่า "นิดเดียว" หลอกหลอนบ้าง สารภาพมาในคอมเมนต์หน่อย!
.
#ToxicOffice #ชีวิตมนุษย์เงินเดือน #หัวหน้าในตำนาน #แก้งานวนไป #ออฟฟิศหรรษา #การเมืองในออฟฟิศ
```

### Instagram Caption Template
```text
ร่างกายต้องการเตียงนอน แต่บัญชีธนาคารต้องการเงินเดือน... 💸💀
แท็กเพื่อนที่วันนี้อยากลาออกเป็นรอบที่ 8!
.
.
#toxicoffice #officememe #ชีวิตคนทำงาน #มนุษย์ออฟฟิศ #ทำงานวนไป #เหนื่อยแต่ต้องทน #วัยรุ่นสร้างตัว
```

### TikTok Caption Template
```text
17:59 น. คือเวลาศักดิ์สิทธิ์ อย่าริอาจเดินมาบรีฟงาน! 🚫⏰ #ToxicOffice #มนุษย์เงินเดือน #เรื่องนี้ต้องเล่า #คลิปตลก #fyp #ชีวิตทํางาน
```
