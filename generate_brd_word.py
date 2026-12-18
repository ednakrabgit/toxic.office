import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def create_document():
    doc = docx.Document()
    
    # Page setup - Margins (Normal 1 inch)
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.9)
        section.right_margin = Inches(0.9)
        section.different_first_page_header_footer = True
        
        # Header / Footer
        footer = section.footer
        p_ft = footer.paragraphs[0]
        p_ft.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p_ft.paragraph_format.space_before = Pt(12)
        r_ft = p_ft.add_run("Toxic Office Automation System - Confidential & Proprietary | หน้า ")
        r_ft.font.size = Pt(8.5)
        r_ft.font.color.rgb = RGBColor(148, 163, 184)

    # Styles Setup
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Sarabun'
    normal_style.font.size = Pt(10.5)
    normal_style.font.color.rgb = RGBColor(30, 41, 59)
    normal_style.paragraph_format.space_after = Pt(4)
    normal_style.paragraph_format.line_spacing = 1.15

    # Helper styling functions
    def set_cell_background(cell, fill_hex):
        tcPr = cell._tc.get_or_add_tcPr()
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
        tcPr.append(shd)

    def set_cell_margins(cell, top=120, bottom=120, left=160, right=160):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = parse_xml(f'''
            <w:tcMar {nsdecls("w")}>
                <w:top w:w="{top}" w:type="dxa"/>
                <w:bottom w:w="{bottom}" w:type="dxa"/>
                <w:left w:w="{left}" w:type="dxa"/>
                <w:right w:w="{right}" w:type="dxa"/>
            </w:tcMar>
        ''')
        tcPr.append(tcMar)

    def set_table_borders(table, color="D1D5DB", sz="4", val="single"):
        tblPr = table._tbl.tblPr
        borders = parse_xml(f'''
            <w:tblBorders {nsdecls("w")}>
                <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
                <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
                <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
                <w:insideV w:val="none"/>
                <w:left w:val="none"/>
                <w:right w:val="none"/>
            </w:tblBorders>
        ''')
        tblPr.append(borders)

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Sarabun'
        run.font.size = Pt(16)
        run.font.color.rgb = RGBColor(15, 23, 42) # Slate 900
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Sarabun'
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(2, 132, 199) # Sky 600
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Sarabun'
        run.font.size = Pt(11)
        run.font.color.rgb = RGBColor(71, 85, 105) # Slate 600
        return p

    def add_callout(text, title="ข้อเสนอแนะสำคัญ (Key Recommendation)", border_color="0284C7", bg_color="F0F9FF"):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        set_cell_background(cell, bg_color)
        set_cell_margins(cell, top=120, bottom=120, left=180, right=180)
        
        tcPr = cell._tc.get_or_add_tcPr()
        borders = parse_xml(f'''
            <w:tcBorders {nsdecls("w")}>
                <w:left w:val="single" w:sz="24" w:space="0" w:color="{border_color}"/>
                <w:top w:val="none"/>
                <w:right w:val="none"/>
                <w:bottom w:val="none"/>
            </w:tcBorders>
        ''')
        tcPr.append(borders)
        
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.15
        r_title = p.add_run(f"📌 {title}\n")
        r_title.bold = True
        r_title.font.name = 'Sarabun'
        r_title.font.size = Pt(10.5)
        if border_color == "0284C7":
            r_title.font.color.rgb = RGBColor(2, 132, 199)
        elif border_color == "10B981":
            r_title.font.color.rgb = RGBColor(16, 185, 129)
        else:
            r_title.font.color.rgb = RGBColor(217, 119, 6)
        
        r_text = p.add_run(text)
        r_text.font.name = 'Sarabun'
        r_text.font.size = Pt(9.5)
        r_text.font.color.rgb = RGBColor(51, 65, 85)
        
        p_space = doc.add_paragraph()
        p_space.paragraph_format.space_before = Pt(0)
        p_space.paragraph_format.space_after = Pt(2)

    def style_table(table, col_widths, headers, data, align_cols=None):
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_borders(table)
        
        # Header Row
        hdr_row = table.rows[0]
        for i, header_text in enumerate(headers):
            cell = hdr_row.cells[i]
            cell.text = header_text
            set_cell_background(cell, "1E3A8A") # Navy Blue
            set_cell_margins(cell, top=140, bottom=140, left=140, right=140)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if i != 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            for r in p.runs:
                r.bold = True
                r.font.name = 'Sarabun'
                r.font.size = Pt(9.5)
                r.font.color.rgb = RGBColor(255, 255, 255)

        # Data Rows
        for r_idx, row_data in enumerate(data):
            row = table.add_row()
            bg_hex = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
            for c_idx, cell_value in enumerate(row_data):
                cell = row.cells[c_idx]
                cell.text = str(cell_value)
                set_cell_background(cell, bg_hex)
                set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.1
                if align_cols and c_idx in align_cols:
                    p.alignment = align_cols[c_idx]
                else:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                for r in p.runs:
                    r.font.name = 'Sarabun'
                    r.font.size = Pt(9)
                    r.font.color.rgb = RGBColor(51, 65, 85)

        # Set Column Widths
        for row in table.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Inches(w)
                
        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.space_before = Pt(0)
        p_sp.paragraph_format.space_after = Pt(4)

    # ==================== COVER / TITLE BLOCK ====================
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_before = Pt(24)
    title_p.paragraph_format.space_after = Pt(4)
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = title_p.add_run("BUSINESS REQUIREMENTS DOCUMENT (BRD)\n")
    r_sub.font.name = 'Sarabun'
    r_sub.font.size = Pt(13)
    r_sub.font.bold = True
    r_sub.font.color.rgb = RGBColor(2, 132, 199)

    r_title = title_p.add_run("ระบบบริหารจัดการคอนเทนต์ AI และโพสต์อัตโนมัติ\n\"TOXIC OFFICE AUTOMATION SYSTEM\"")
    r_title.font.name = 'Sarabun'
    r_title.font.size = Pt(20)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(15, 23, 42)

    meta_p = doc.add_paragraph()
    meta_p.paragraph_format.space_before = Pt(6)
    meta_p.paragraph_format.space_after = Pt(18)
    meta_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_meta = meta_p.add_run("Version: 1.0 (Detailed Engineering & Business Specification)\nTarget Deployment: Google Cloud Run (Serverless Container)\nRepository: https://github.com/ednakrabgit/toxic.office")
    r_meta.font.name = 'Sarabun'
    r_meta.font.size = Pt(9.5)
    r_meta.font.color.rgb = RGBColor(100, 116, 139)

    # Document Control Table
    doc_control_headers = ["หัวข้อ", "รายละเอียด"]
    doc_control_data = [
        ["ชื่อระบบ (System Name)", "Toxic Office - AI Content Generation & Social Auto-Post Hub"],
        ["เจ้าของโครงการ (Project Owner)", "ทีมงานเพจและช่องคอนเทนต์ Toxic Office"],
        ["สถานะเอกสาร (Document Status)", "Approved for Development / Ready for Sprint Planning"],
        ["กลุ่มเป้าหมายผู้ใช้งาน", "Content Creators, Copywriters, Social Media Admins, Marketing Leads"],
        ["เทคโนโลยีหลัก (Core Stack)", "Next.js, Python FastAPI/Worker, Cloud Run, Cloud Tasks, Cloud SQL, GCS"],
        ["ช่องทางเผยแพร่หลัก", "Facebook Page, Instagram (Feed & Reels), TikTok"]
    ]
    tbl_ctrl = doc.add_table(rows=1, cols=2)
    style_table(tbl_ctrl, [2.2, 4.8], doc_control_headers, doc_control_data, {0: WD_ALIGN_PARAGRAPH.LEFT})

    # ==================== SECTION 1: บทสรุปผู้บริหาร ====================
    add_h1("1. บทสรุปผู้บริหารและที่มาของโครงการ (Executive Summary)")
    doc.add_paragraph(
        "แบรนด์และช่องคอนเทนต์ \"Toxic Office\" มุ่งเน้นการสร้างสรรค์คอนเทนต์ตลกร้าย เสียดสีชีวิตการทำงาน มนุษย์ออฟฟิศ และวัฒนธรรมองค์กร "
        "ผ่านรูปแบบภาพการ์ตูนแก๊ก (Meme / Webtoon Comic Strip) และวิดีโอคลิปสั้นแนวตั้ง (TikTok, Instagram Reels, Facebook Reels) "
        "ซึ่งเป็นคอนเทนต์ที่สร้างยอด Engagement สูงและเข้าถึงกลุ่มคนทำงานวัย 20-45 ปีได้อย่างรวดเร็ว"
    )
    doc.add_paragraph(
        "อย่างไรก็ตาม การผลิตคอนเทนต์ในปัจจุบันประสบปัญหาคอขวด (Bottlenecks) หลายประการ ได้แก่:\n"
        "1. ความไม่คงที่ของตัวละคร (Lack of Character Consistency): การใช้ AI ทั่วไปสร้างภาพมักได้หน้าตาตัวละครเปลี่ยนไปทุกครั้ง ทำให้ไม่สามารถสร้างคาแรกเตอร์แบรนด์ที่คนดูจดจำได้\n"
        "2. ความกระจัดกระจายของไอเดียและ Prompt: ไอเดียและ Prompt มักสูญหาย ไม่มีการบันทึกประวัติเพื่อนำมาต่อยอดหรือ Gen ซ้ำ\n"
        "3. ความสิ้นเปลืองเวลาในการโพสต์ (Manual Platform Switching): แอดมินต้องสลับเปิดหน้าเว็บ Facebook, IG, TikTok โหลดไฟล์รูป แล้ว Copy แคปชันทีละแพลตฟอร์ม ทำให้เสียเวลาและเกิดความผิดพลาดบ่อยครั้ง\n"
        "4. การทำงานร่วมกันของแอดมินหลายคน: ขาดศูนย์กลางการตรวจสอบ (Approval Workflow) และบันทึกประวัติ (Audit Log)"
    )
    doc.add_paragraph(
        "โครงการนี้จึงเป็นการพัฒนาเว็บแอปพลิเคชันส่วนกลาง (Admin Web Portal) สำหรับแอดมินทุกคน เพื่อรวมศูนย์การจัดการตัวละคร คลังไอเดีย สั่ง AI สร้างภาพ/วิดีโอ "
        "และกดโพสต์กระจายไปยังทุกโซเชียลมีเดียได้ในคลิกเดียว พร้อมทั้งรันบน Google Cloud Run ที่มีความเสถียรและประหยัดต้นทุน"
    )

    add_callout(
        "เป้าหมายเชิงธุรกิจ (Business ROI): ช่วยให้ทีมงานลดเวลาการผลิตและโพสต์คอนเทนต์ลงได้ถึง 80% (จาก 1-2 ชั่วโมงเหลือไม่เกิน 5-10 นาทีต่อชิ้นงาน) "
        "และเพิ่มความถี่ในการโพสต์จากวันละ 1 โพสต์ เป็นวันละ 3-5 โพสต์ในหลายช่องทาง ส่งผลให้ยอดการเข้าถึง (Reach) และผู้ติดตามเติบโตแบบก้าวกระโดด",
        "ผลลัพธ์ที่คาดหวังทางธุรกิจ (Expected Business ROI)"
    )

    # ==================== SECTION 2: บทบาทผู้ใช้งาน ====================
    add_h1("2. บทบาทผู้ใช้งานและการกำหนดสิทธิ์ (User Roles & RBAC)")
    doc.add_paragraph(
        "เนื่องจากระบบมีผู้ดูแลระบบ (Admin) หลายคน จึงต้องมีระบบจัดการสิทธิ์การเข้าถึง (Role-Based Access Control) "
        "เพื่อแบ่งหน้าที่ความรับผิดชอบอย่างชัดเจน และป้องกันการแก้ไขหรือโพสต์ข้อมูลโดยไม่ได้รับอนุญาต:"
    )

    role_headers = ["บทบาท (Role)", "สิทธิ์การเข้าถึง (Permissions)", "หน้าที่หลักในระบบ"]
    role_data = [
        ["Super Admin", "เข้าถึงได้ทุกเมนู, จัดการสมาชิก Admin, ตั้งค่า API Key, ดู Audit Log และ Cost Tracking", "เจ้าของระบบ / ผู้จัดการฝ่ายเทคนิค"],
        ["Content Creator (Admin)", "เพิ่ม/แก้ไขตัวละคร, สร้างไอเดีย, สั่ง Gen ภาพ/คลิป, ตั้งค่าแคปชัน, สั่งโพสต์", "ครีเอเตอร์ / กราฟิก / แอดมินสร้างคอนเทนต์"],
        ["Reviewer / Approver", "ตรวจทานคอนเทนต์, อนุมัติ (Approve) หรือส่งกลับแก้ไข (Reject), สั่งโพสต์", "หัวหน้าทีมบรรณาธิการ / Social Lead"],
        ["System Worker (Bot)", "สิทธิ์เบื้องหลังผ่าน API สำหรับประมวลผลงานคิว AI และส่ง Webhook", "Service Account ประมวลผลบน Cloud"]
    ]
    tbl_roles = doc.add_table(rows=1, cols=3)
    style_table(tbl_roles, [1.8, 3.2, 2.0], role_headers, role_data)

    # ==================== SECTION 3: ข้อกำหนดเชิงฟังก์ชันอย่างละเอียด ====================
    add_h1("3. ข้อกำหนดเชิงฟังก์ชันของระบบ (Detailed Functional Requirements)")

    # 3.1 Authentication
    add_h2("3.1 ระบบยืนยันตัวตนและความปลอดภัย (Authentication & Admin Portal)")
    doc.add_paragraph(
        "• FR-1.1: หน้าลงชื่อเข้าใช้ (Login Page) มีการเข้ารหัสผ่านแบบ BCrypt/Argon2 และป้องกัน Brute-force Attack (จำกัดการล็อกอินผิดพลาดไม่เกิน 5 ครั้ง)\n"
        "• FR-1.2: รองรับบัญชีแอดมินหลายคน (Multi-admin) โดยแต่ละคนมีโปรไฟล์ ชื่อนามสกุล อีเมล และบทบาท (Role)\n"
        "• FR-1.3: ระบบ Session Management ใช้ JSON Web Token (JWT) ใน HttpOnly & Secure Cookie พร้อมระบบ Auto-logout เมื่อไม่มีการใช้งานเกินเวลาที่กำหนด\n"
        "• FR-1.4 (แนะนำ): รองรับ Two-Factor Authentication (2FA) ผ่าน Google Authenticator หรือ TOTP App สำหรับบัญชีระดับ Super Admin\n"
        "• FR-1.5: ระบบบันทึกประวัติการกระทำ (Audit Log) บันทึกว่าแอดมินคนใดล็อกอินเวลาไหน สั่ง Gen อะไร และสั่งโพสต์คอนเทนต์ใดบ้าง"
    )

    # 3.2 Character Vault
    add_h2("3.2 ระบบบริหารจัดการตัวละคร (Character Consistency Vault)")
    doc.add_paragraph(
        "เพื่อแก้ปัญหาจุดอ่อนที่สำคัญที่สุดของภาพการ์ตูน AI คือ \"หน้าตาตัวละครเปลี่ยนไปทุกครั้งที่ Gen\" ระบบต้องมีโมดูลเก็บ Character Bible:"
    )
    doc.add_paragraph(
        "• FR-2.1: หน้าจอสร้างและแก้ไขข้อมูลตัวละคร (Character Profile Studio)\n"
        "• FR-2.2: การจัดเก็บข้อมูลของตัวละครแต่ละตัว ประกอบด้วย:\n"
        "   - ชื่อตัวละคร (Name) และบทบาทในออฟฟิศ (Role เช่น บอสเผด็จการ, น้องฝึกงาน Gen Z, โปรแกรมเมอร์ขอบตาดำ)\n"
        "   - คำบรรยายลักษณะนิสัยและคำพูดติดปาก (Personality & Catchphrases)\n"
        "   - Master Fixed Prompt: ชุดคำสั่ง Prompt ภาษาอังกฤษมาตรฐานที่ระบุใบหน้า ทรงผม เสื้อผ้า สไตล์การวาด เพื่อให้นำไปต่อหัว Prompt เสมอ\n"
        "   - Reference Images (Image Seeds): รูปภาพอ้างอิงของตัวละครหลายมุมมอง (หน้าตรง, 45 องศา, สีหน้าโกรธ/ขำ/เหนื่อยล้า) เพื่อนำไปป้อนเป็น Reference สำหรับโมเดล AI\n"
        "   - Voice ID Profile: รหัสเสียงสังเคราะห์ (TTS Voice Model) สำหรับสร้างเสียงพากย์ในคลิปวิดีโอ\n"
        "• FR-2.3: ระบบเลือกตัวละครแบบ Multi-select เพื่อนำไปปรากฏในฉากเดียวกัน (เช่น บอสกำลังด่าน้องมายด์ และพี่กอล์ฟนั่งเหงื่อตกอยู่ข้างหลัง)"
    )

    # 3.3 Content & Prompt Studio
    add_h2("3.3 คลังไอเดียและระบบออกแบบ Prompt (Content & Prompt Studio)")
    doc.add_paragraph(
        "• FR-3.1: Idea Box: ระบบจดบันทึกไอเดียมุกตลก เหตุการณ์ Toxic ในที่ทำงาน ข่าวไวรัล หรือบทสนทนาฮิตๆ เพื่อนำมาต่อยอดเป็นคอนเทนต์\n"
        "• FR-3.2: Dynamic Prompt Builder: ระบบประกอบคำสั่ง Prompt อัตโนมัติ โดยนำ Master Prompt ของตัวละครที่เลือก มารวมกับฉากสถานการณ์ (Scenario), มุมกล้อง (Camera Angle), สไตล์การวาด (Style Preset) และสัดส่วนภาพ\n"
        "• FR-3.3: Preset Styles: มีสไตล์ภาพสำเร็จรูปให้เลือกคลิก เช่น:\n"
        "   - Modern Webtoon / Manhwa (เส้นคม สีสดใส มุกตลกสไตล์เกาหลี)\n"
        "   - Satirical Comic Strip (การ์ตูนช่องแก๊ก ล้อเลียน ลายเส้นตลก)\n"
        "   - 3D Stylized Caricature (ภาพการ์ตูน 3D ล้อเลียน ทรงพลัง)\n"
        "• FR-3.4: Social Caption Generator: ช่องเตรียมข้อความแคปชันและแฮชแท็กแยกรายแพลตฟอร์ม (Facebook, IG, TikTok) พร้อมปุ่ม Generate Caption ด้วย AI แนะนำข้อความกวนๆ ที่เหมาะกับแต่ละช่องทาง"
    )

    # 3.4 AI Generation Engine
    add_h2("3.4 ระบบ AI Generation (ภาพการ์ตูน คลิปสั้น และประวัติการสร้าง)")
    doc.add_paragraph(
        "• FR-4.1: ระบบสร้างภาพการ์ตูน (Cartoon Image Generation):\n"
        "   - รองรับการ Gen ทั้งภาพเดี่ยว (Single Gag), ภาพคู่เปรียบเทียบ (Before/After หรือ Expectations vs Reality), และการ์ตูนช่อง (2-4 Panels Comic Strip)\n"
        "   - เลือกสัดส่วนภาพได้: 1:1 (FB/IG Post), 4:5 (IG Portrait), 9:16 (Story/TikTok)\n"
        "• FR-4.2: ระบบสร้างคลิปวิดีโอสั้น (Short Video Generation):\n"
        "   - รองรับทั้งแบบ Image-to-Video (นำภาพการ์ตูนที่ Gen สวยที่สุดมาขยับการเคลื่อนไหว) และ Text-to-Video\n"
        "   - ระบบสร้างเสียงพากย์อัตโนมัติ (Thai TTS) จากสคริปต์บทสนทนา พร้อม Sync เสียงเข้ากับจังหวะวิดีโอ\n"
        "   - ความยาวคลิป 5-15 วินาที สัดส่วน 9:16 สำหรับ TikTok และ Reels โดยเฉพาะ\n"
        "• FR-4.3: การสร้างสะสมหลายครั้งและประวัติเวอร์ชัน (Iteration & Versioning History):\n"
        "   - เมื่อสั่ง Gen ซ้ำจาก Prompt เดียวกัน ระบบจะไม่ลบของเก่า แต่จะเพิ่มเป็น Version ใหม่ (v1, v2, v3, ...) ให้แอดมินเปิดดูและเปรียบเทียบเคียงข้างกันได้\n"
        "   - มีปุ่ม \"Select as Primary\" เพื่อเลือกเวอร์ชันที่ดีที่สุดสำหรับนำไปใช้โพสต์จริง\n"
        "• FR-4.4: สถานะของคอนเทนต์ (Content Lifecycle States):\n"
        "   - Draft: ไอเดียที่ยังไม่เคยสั่ง Gen\n"
        "   - Queued: ส่งเข้าคิวประมวลผลแล้ว\n"
        "   - Generating: AI กำลังสร้างภาพ/วิดีโอ\n"
        "   - Generated: สร้างเสร็จแล้ว มีผลลัพธ์พร้อมตรวจ\n"
        "   - In Review: อยู่ระหว่างรอ Approver ตรวจทาน\n"
        "   - Approved: ตรวจผ่านแล้ว พร้อมโพสต์\n"
        "   - Posting: กำลังดำเนินการโพสต์\n"
        "   - Posted: โพสต์ขึ้นโซเชียลสำเร็จครบทุกช่องทางที่เลือก\n"
        "   - Failed: เกิดข้อผิดพลาด (พร้อมบันทึกสาเหตุ เช่น Token หมด หรือ Session หลุด)"
    )

    # 3.5 Auto-Post Engine
    add_h2("3.5 ระบบเผยแพร่อัตโนมัติ (Multi-Platform Social Auto-Post Engine)")
    doc.add_paragraph(
        "ตามความต้องการที่ระบุ: \"ระบบ post facebook / IG / TikTok อัตโนมัติ โดยเป็น multi selection โดยต้องเปิด และ login หน้า facebook / IG / TikTok ไว้รอ\"\n\n"
        "ระบบออกแบบให้รองรับ 2 สถาปัตยกรรมหลัก เพื่อความยืดหยุ่นและความปลอดภัยสูงสุด:"
    )

    post_headers = ["ด้านการเปรียบเทียบ", "แบบที่ 1: Local Session / Browser Extension", "แบบที่ 2: Official REST API (ทางเลือกแนะนำ)"]
    post_data = [
        ["วิธีการทำงาน", "แอดมินเปิดหน้าเว็บ FB, IG, TikTok และ Login ค้างไว้บนเครื่อง แล้วใช้ Extension/Helper สั่งเปิดแท็บและกรอกโพสต์อัตโนมัติ", "เว็บแอปบน Cloud Run เชื่อมต่อผ่าน Meta Graph API และ TikTok Content Posting API โดยตรง"],
        ["ข้อดีหลัก", "ไม่ต้องขอ App Review / ไม่ติดปัญหาข้อจำกัดการขอสิทธิ์ API จาก Meta และ TikTok ใช้บัญชีส่วนบุคคลหรือเพจที่มีอยู่ได้ทันที", "ทำงานบน Cloud แบบอัตโนมัติ 100% ตลอด 24/7 แอดมินสามารถปิดเครื่องคอมพิวเตอร์ได้เลย"],
        ["ข้อควรระวัง", "หากแพลตฟอร์มปรับเปลี่ยนหน้าเว็บ (UI/DOM Change) ต้องอัปเดตสคริปต์ และเครื่องคอมพิวเตอร์ต้องเปิดหน้าเว็บทิ้งไว้", "ต้องสมัครบัญชี Developer และผ่านขั้นตอนการยืนยันตัวตนแอปพลิเคชันจากแพลตฟอร์ม"],
        ["ความเหมาะสม", "เหมาะมากสำหรับช่วงเริ่มต้น (Phase 1 MVP) ที่ต้องการความรวดเร็วและใช้ Session เดิมที่ล็อกอินอยู่แล้ว", "เหมาะสำหรับช่วงขยายงาน (Scale-up Phase) ที่ต้องการตั้งเวลาโพสต์ล่วงหน้าข้ามคืน"]
    ]
    tbl_post = doc.add_table(rows=1, cols=3)
    style_table(tbl_post, [1.8, 2.6, 2.6], post_headers, post_data)

    add_callout(
        "สถาปัตยกรรมที่แนะนำ (Hybrid Approach): ให้เริ่มต้นพัฒนาแบบ Local Session Companion (Chrome Extension หรือ Local Playwright Helper) "
        "โดยมี Checkbox บนหน้าเว็บแอป [x] Facebook Page [x] Instagram [x] TikTok เมื่อแอดมินกด \"Post Selected\" ระบบจะส่งข้อมูลไปสั่งให้ Browser แท็บที่เปิดรออยู่ทำการอัปโหลดรูป/คลิปและวางแคปชันให้อัตโนมัติ "
        "และเตรียม Architecture ให้สามารถเสียบ Official API เข้ามาในอนาคตได้ทันที",
        "คำแนะนำเชิงสถาปัตยกรรมสำหรับการโพสต์อัตโนมัติ (Posting Strategy)"
    )

    # ==================== SECTION 4: สถาปัตยกรรมระบบ ====================
    add_h1("4. สถาปัตยกรรมระบบบน Google Cloud Run (System Architecture)")
    doc.add_paragraph(
        "ระบบได้รับการออกแบบให้รันบน Google Cloud Platform (GCP) โดยเน้นสถาปัตยกรรม Serverless และ Microservices "
        "เพื่อรองรับงานประมวลผล AI หนักๆ และช่วยประหยัดค่าใช้จ่ายได้สูงสุด:"
    )

    arch_headers = ["คอมโพเนนต์ (Component)", "เทคโนโลยีที่เลือกใช้", "บทบาทและหน้าที่"]
    arch_data = [
        ["Admin Web Portal (Frontend)", "Next.js 15 (React 19) + Tailwind CSS + shadcn/ui", "หน้าจอควบคุมสำหรับแอดมิน คลังตัวละคร หน้าจอ Prompt Studio และหน้าต่างสั่งโพสต์"],
        ["Backend API Service", "Next.js Server Actions หรือ Python FastAPI", "จัดการ Authentication, CRUD ฐานข้อมูล, ตรวจสอบสิทธิ์ และสร้างงานเข้าคิว"],
        ["Background Worker Service", "Python (FastAPI + Celery/RQ) บน Cloud Run", "รับงานจากคิวไปเรียก AI สร้างภาพ/วิดีโอ ใส่ลายน้ำ ตัดต่อเสียง และอัปโหลดเข้า Storage"],
        ["Task Queue System", "Google Cloud Tasks หรือ Cloud Pub/Sub", "จัดการคิวงานแบบอะซิงโครนัส (Asynchronous Queue) เพื่อไม่ให้เว็บแอปเกิด Timeout ระหว่างรอ AI"],
        ["Relational Database", "Google Cloud SQL (PostgreSQL)", "จัดเก็บข้อมูลแอดมิน, โปรไฟล์ตัวละคร, แคปชัน, ประวัติ Prompt, และ Audit Logs"],
        ["Media Object Storage", "Google Cloud Storage (GCS)", "จัดเก็บรูปภาพต้นฉบับ, รูปตัวละครอ้างอิง, ไฟล์เสียง TTS และไฟล์วิดีโอที่เรนเดอร์เสร็จ"],
        ["Secret Management", "Google Cloud Secret Manager", "จัดเก็บ API Key (Gemini, AI Video, Social Tokens) และ Database Credentials อย่างปลอดภัย"]
    ]
    tbl_arch = doc.add_table(rows=1, cols=3)
    style_table(tbl_arch, [1.8, 2.4, 2.8], arch_headers, arch_data)

    # ==================== SECTION 5: โครงสร้างฐานข้อมูล ====================
    add_h1("5. โครงสร้างฐานข้อมูลหลัก (Database Schema Design)")
    doc.add_paragraph(
        "ตารางข้อมูลหลักในระบบ PostgreSQL ออกแบบมาเพื่อรองรับการเก็บประวัติแบบหลายเวอร์ชัน และเชื่อมโยงหลายตัวละครเข้ากับฉากเดียวกัน:"
    )

    db_headers = ["ชื่อตาราง (Table)", "ฟิลด์สำคัญ (Key Columns)", "คำอธิบายความสัมพันธ์"]
    db_data = [
        ["users", "id, email, password_hash, full_name, role, is_active, last_login_at", "เก็บข้อมูลบัญชีผู้ดูแลระบบ (Admin)"],
        ["characters", "id, name, office_role, bio, fixed_master_prompt, default_voice_id, is_active", "เก็บโปรไฟล์ตัวละครและ Master Prompt ประจำตัว"],
        ["character_references", "id, character_id, image_url, angle_tag, is_primary_seed", "เก็บรูปภาพอ้างอิง (Seeds) ของตัวละครหลายๆ มุม"],
        ["contents", "id, title, raw_idea, fb_caption, ig_caption, tiktok_caption, status, created_by", "เก็บไอเดียคอนเทนต์ แคปชันแต่ละแพลตฟอร์ม และสถานะงาน"],
        ["content_characters", "content_id, character_id", "ตารางเชื่อม Many-to-Many สำหรับเลือกหลายตัวละครใน 1 คอนเทนต์"],
        ["generations", "id, content_id, media_type, version_number, prompt_used, media_url, is_selected", "เก็บผลงานภาพ/วิดีโอแต่ละเวอร์ชันที่ Gen ออกมา รองรับการ Gen ซ้ำ"],
        ["post_logs", "id, generation_id, platform, post_method, status, post_url, error_log, posted_at", "เก็บบันทึกประวัติการโพสต์ไปยัง FB, IG, TikTok และผลการโพสต์"],
        ["audit_logs", "id, user_id, action, target_entity, details, ip_address, created_at", "เก็บบันทึกการทำงานของแอดมินทุกคน เพื่อความโปร่งใสและปลอดภัย"]
    ]
    tbl_db = doc.add_table(rows=1, cols=3)
    style_table(tbl_db, [1.8, 2.7, 2.5], db_headers, db_data)

    # ==================== SECTION 6: ข้อแนะนำเพิ่มเติมที่ควรมีอย่างยิ่ง ====================
    add_h1("6. สิ่งที่ควรมีเพิ่มเติมอย่างละเอียด (Critical Recommendations)")
    doc.add_paragraph(
        "เพื่อให้ระบบ Toxic Office เป็นแพลตฟอร์มการผลิตคอนเทนต์ระดับมืออาชีพที่ใช้งานได้จริง สร้างยอดไวรัลได้สูงสุด "
        "และปลอดภัยต่อบัญชีโซเชียลมีเดีย ขอแนะนำให้เพิ่มฟังก์ชันสำคัญดังต่อไปนี้:"
    )

    recomms = [
        ("1. ระบบใส่กรอบหัวมุกและลายน้ำอัตโนมัติ (Meme Headline & Watermark Overlay)",
         "ในวงการคอนเทนต์แก๊กออฟฟิศ สิ่งที่ทำให้คนหยุดดู (Thumb Stop) ใน 1 วินาทีแรกคือ \"กรอบข้อความหัวมุกสีขาวด้านบน\" เช่น \"เมื่อหัวหน้าบอกว่า: ขอแก้นิดเดียว...\" "
         "ระบบควรมี Engine (ใช้ Canvas API หรือ FFmpeg) นำภาพการ์ตูนที่ Gen เสร็จมาใส่แถบข้อความหัวมุกฟอนต์ภาษาไทยยอดนิยม พร้อมใส่โลโก้เพจ Toxic Office ลายน้ำโปร่งแสง "
         "เพื่อป้องกันเพจอื่นขโมยรูปไปใช้โดยไม่ให้เครดิต"),

        ("2. คลังเสียงพากย์การ์ตูนและซาวด์เอฟเฟกต์ (Thai Voice Acting & SFX Library)",
         "สำหรับคลิปสั้น TikTok และ Reels คอนเทนต์ที่ไวรัลมักมีเสียงพากย์กวนๆ และเสียง Sound Effects ประกอบ (เช่น เสียงตบมุก 'ตึ่งโป๊ะ', เสียงถอนหายใจ, เสียงจิ้งหรีด, เสียงแก้วแตก) "
         "ระบบควรมีแท็บให้กดเลือกใส่เสียง SFX ที่จุดจังหวะหักมุมของคลิป และเชื่อมต่อเสียงสังเคราะห์ไทย (Edge-TTS / ElevenLabs) โดยล็อกเสียงเฉพาะให้ตัวละครแต่ละตัว"),

        ("3. ปฏิทินคอนเทนต์และระบบตั้งเวลาโพสต์ตามช่วงเวลาพีค (Content Calendar & Peak Time Posting)",
         "พฤติกรรมของมนุษย์ออฟฟิศมีช่วงเวลาเล่นโซเชียลที่เฉพาะเจาะจงมาก:\n"
         "  - ช่วงเช้า (07:30 - 08:30 น.): ช่วงเดินทางมาทำงาน / สแกนนิ้ว -> เหมาะกับมุกไม่อยากตื่น มุกรถติด\n"
         "  - ช่วงเที่ยง (12:00 - 13:00 น.): พักกินข้าว -> เหมาะกับมุกกินอะไรดี มุกนินทาในออฟฟิศ\n"
         "  - ช่วงเย็น (17:30 - 18:30 น.): ก่อนเลิกงาน -> เหมาะกับมุกบรีฟงานนาทีสุดท้าย มุกสแกนนิ้วเลิกงาน\n"
         "  - ช่วงดึกวันอาทิตย์ (20:00 - 22:00 น.): เหมาะกับมุก Sunday Night Depression กลัววันจันทร์\n"
         "ระบบควรมีปฏิทินที่ตั้งเวลาโพสต์อัตโนมัติตาม Golden Slots เหล่านี้"),

        ("4. ระบบควบคุมงบประมาณค่า AI (AI Cost & Token Usage Guardrails)",
         "การสร้างภาพและวิดีโอด้วย AI มีต้นทุนต่อครั้ง (เช่น ภาพละ 0.02 - 0.05 USD, วิดีโอคลิปละ 0.10 - 0.30 USD) "
         "หากแอดมินกด Gen เล่นเพลินๆ อาจทำให้ค่าใช้จ่ายบานปลาย ระบบจึงควรมี:\n"
         "  - Dashboard แสดงค่าใช้จ่าย AI สะสมประจำเดือน\n"
         "  - โควตาการ Gen รายวันสำหรับแอดมินแต่ละคน (Daily Cap)\n"
         "  - ระบบแจ้งเตือนเมื่อค่าบริการแตะ 80% ของงบประมาณที่ตั้งไว้"),

        ("5. ระบบกลไกป้องกันบัญชีโดนแบน (Anti-Ban & Safe Posting Safeguards)",
         "การใช้สคริปต์โพสต์อัตโนมัติบนโซเชียลมีเดียมีความเสี่ยงที่จะถูกอัลกอริทึมของ Facebook/TikTok มองว่าเป็นสแปมบ็อต ระบบจึงต้องใส่ฟังก์ชันความปลอดภัย:\n"
         "  - Randomized Delay: หน่วงเวลาสุ่ม 30-90 วินาทีระหว่างการโพสต์แต่ละแพลตฟอร์ม\n"
         "  - Human-like Typing Simulation: การพิมพ์แคปชันแบบจำลองการกดแป้นพิมพ์ ไม่ใช่วางข้อความก้อนใหญ่พรวดเดียว\n"
         "  - Session Health Indicator: แสดงสถานะว่า Session ของ FB/IG/TikTok ยังคงใช้งานได้อยู่หรือไม่ ก่อนที่แอดมินจะกดปุ่มโพสต์"),

        ("6. ระบบแจ้งเตือนผ่าน LINE Notify / Telegram Bot",
         "เมื่อแอดมินสั่ง Gen ภาพหรือวิดีโอที่ใช้เวลาหลายนาที หรือเมื่อระบบทำการโพสต์ขึ้น Facebook/TikTok เรียบร้อยแล้ว "
         "ควรมีบ็อตส่งการแจ้งเตือนพร้อมรูปภาพพรีวิวเข้ากลุ่ม LINE ของทีมงาน เพื่อให้ทุกคนรับทราบพร้อมกันโดยไม่ต้องเปิดหน้าจอเว็บค้างไว้")
    ]

    for title, desc in recomms:
        add_h2(title)
        doc.add_paragraph(desc)

    # ==================== SECTION 7: แผนการพัฒนา ====================
    add_h1("7. แผนการพัฒนาและประมาณการงบประมาณ (Roadmap & Infrastructure Cost)")
    
    plan_headers = ["ระยะเวลา (Sprint)", "รายการฟังก์ชันที่พัฒนา (Deliverables)", "เป้าหมายการส่งมอบ"]
    plan_data = [
        ["Sprint 1 (Week 1-2)", "Setup Cloud Run, Docker, Database, ระบบ Login Multi-Admin, โมดูล Character Vault", "แอดมินล็อกอินได้ จัดการตัวละครและไอเดียได้"],
        ["Sprint 2 (Week 3-4)", "ระบบ Prompt Studio, ต่อเชื่อม AI Image & Video Gen, ระบบ Versioning และ Preview", "สั่ง Gen ภาพและวิดีโอสะสมได้หลายรอบ"],
        ["Sprint 3 (Week 5-6)", "พัฒนา Local Browser Extension/Helper สำหรับโพสต์ FB, IG, TikTok และระบบ Log", "คลิกเดียวโพสต์ได้ 3 แพลตฟอร์มพร้อมกัน"],
        ["Sprint 4 (Week 7)", "ใส่กรอบข้อความหัวมุก/ลายน้ำอัตโนมัติ, ระบบ TTS เสียงพากย์, ทดสอบระบบและเปิดใช้งานจริง", "ระบบพร้อมใช้งานเต็มรูปแบบ Production"]
    ]
    tbl_plan = doc.add_table(rows=1, cols=3)
    style_table(tbl_plan, [1.8, 3.4, 1.8], plan_headers, plan_data)

    cost_headers = ["บริการ (Service)", "ปริมาณการใช้งานประมาณการ", "ค่าใช้จ่ายโดยประมาณ (บาท/เดือน)"]
    cost_data = [
        ["Google Cloud Run (Web + Worker)", "Serverless auto-scale (เปิดใช้ตามคำสั่ง)", "150 - 400 บาท (มี Free Tier รองรับ)"],
        ["Google Cloud SQL (PostgreSQL)", "db-f1-micro / db-g1-small", "350 - 700 บาท"],
        ["Google Cloud Storage (GCS)", "พื้นที่เก็บไฟล์รูปและคลิป 50-100 GB", "50 - 100 บาท"],
        ["AI Image Generation (Imagen 3 / SDXL)", "สร้างเฉลี่ย 300 - 500 ภาพ/เดือน", "300 - 600 บาท"],
        ["AI Video Generation (Kling / Luma / Haiper)", "สร้างเฉลี่ย 60 - 100 คลิป/เดือน", "800 - 1,500 บาท"],
        ["รวมค่าบริการโครงสร้างพื้นฐานและ AI ทั้งหมด", "รองรับการผลิตคอนเทนต์ 60-100 ชุด/เดือน", "ประมาณ 1,650 - 3,300 บาท/เดือน"]
    ]
    tbl_cost = doc.add_table(rows=1, cols=3)
    style_table(tbl_cost, [2.5, 2.5, 2.0], cost_headers, cost_data)

    output_path = r"d:\from_c\desktop\app\toxic.office\BRD_Toxic_Office_Automation_System.docx"
    doc.save(output_path)
    print(f"BRD Word Document successfully created at: {output_path}")

if __name__ == "__main__":
    create_document()
