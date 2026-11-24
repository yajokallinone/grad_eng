# -*- coding: utf-8 -*-
"""
Script to generate filled PDPA docx documents for:
1. ENG-PDPA-F06: Access Control Policy & Data Retention Policy
2. ENG-PDPA-F02: Data Flow Diagram / System Architecture Diagram
"""
import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib import rcParams

rcParams['font.family'] = 'Leelawadee UI'
rcParams['font.size'] = 10

WORKDIR = r"d:\grad_eng"
SRC_F06 = r"C:\Users\ton\.gemini\antigravity\brain\422ed7d6-5b0f-449d-956d-5ecf1e753c41\.user_uploaded\media_1795484303040_699eafb2.docx"
SRC_F02 = r"C:\Users\ton\.gemini\antigravity\brain\422ed7d6-5b0f-449d-956d-5ecf1e753c41\.user_uploaded\media_1795484303040_e31d7a2d.docx"

OUT_F06 = os.path.join(WORKDIR, "06_Access_Control_Retention_Policy_filled.docx")
OUT_F02 = os.path.join(WORKDIR, "02_DFD_System_Architecture_filled.docx")

IMG_DFD = os.path.join(WORKDIR, "dfd_level1.png")
IMG_ARCH = os.path.join(WORKDIR, "system_architecture.png")

# =========================================================================
# 1. GENERATE DIAGRAM IMAGES
# =========================================================================
def generate_dfd_image():
    fig, ax = plt.subplots(figsize=(12, 7.5), dpi=220)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Header Title
    ax.text(50, 96, 'แผนภาพการไหลของข้อมูลระดับ 1 (DFD Level 1 Diagram)', ha='center', va='center', fontsize=14, weight='bold', color='#1e1b4b')
    ax.text(50, 92, 'ระบบเว็บไซต์การศึกษาต่อระดับบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่', ha='center', va='center', fontsize=10, color='#475569')

    # Trust Boundary Box
    tb = patches.FancyBboxPatch((23, 6), 54, 82, boxstyle='round,pad=1.5', edgecolor='#6366f1', facecolor='#f8fafc', linestyle='--', linewidth=1.5)
    ax.add_patch(tb)
    ax.text(50, 85, 'ขอบเขตความเชื่อถือของระบบ (Trust Boundary — HTTPS / Serverless)', ha='center', va='center', fontsize=10, weight='bold', color='#4338ca')

    # External Entities
    user_box = patches.FancyBboxPatch((2, 60), 18, 16, boxstyle='square,pad=0.5', edgecolor='#334155', facecolor='#f1f5f9', linewidth=1.5)
    ax.add_patch(user_box)
    ax.text(11, 70, 'ผู้ใช้งานทั่วไป / นักศึกษา', ha='center', va='center', fontsize=9, weight='bold')
    ax.text(11, 65, '(Public User / Student)\nเว็บเบราว์เซอร์', ha='center', va='center', fontsize=8, color='#475569')

    gpas_box = patches.FancyBboxPatch((2, 18), 18, 18, boxstyle='square,pad=0.5', edgecolor='#dc2626', facecolor='#fef2f2', linewidth=1.5)
    ax.add_patch(gpas_box)
    ax.text(11, 29, 'ระบบรับสมัคร มช. (ภายนอก)', ha='center', va='center', fontsize=8.5, weight='bold', color='#991b1b')
    ax.text(11, 23, 'CMU Reg GPAS\nadmission.reg.cmu.ac.th', ha='center', va='center', fontsize=7.5, color='#b91c1c')

    admin_box = patches.FancyBboxPatch((80, 70), 18, 14, boxstyle='square,pad=0.5', edgecolor='#334155', facecolor='#f1f5f9', linewidth=1.5)
    ax.add_patch(admin_box)
    ax.text(89, 79, 'ผู้ดูแลระบบ / นักพัฒนา', ha='center', va='center', fontsize=9, weight='bold')
    ax.text(89, 74, '(Admin / Developer)\nGitHub 2FA', ha='center', va='center', fontsize=8, color='#475569')

    chatgen_box = patches.FancyBboxPatch((80, 18), 18, 18, boxstyle='square,pad=0.5', edgecolor='#059669', facecolor='#ecfdf5', linewidth=1.5)
    ax.add_patch(chatgen_box)
    ax.text(89, 29, 'ระบบ AI มช. (Chatgen)', ha='center', va='center', fontsize=9, weight='bold', color='#065f46')
    ax.text(89, 23, 'CMU Chatgen API\n(Polar Model LLM)', ha='center', va='center', fontsize=8, color='#047857')

    # Processes
    p1 = patches.Circle((36, 70), 5.5, facecolor='#e0e7ff', edgecolor='#4f46e5', linewidth=1.5)
    ax.add_patch(p1)
    ax.text(36, 71.5, '1.0', ha='center', va='center', fontsize=9, weight='bold', color='#3730a3')
    ax.text(36, 68.5, 'จัดการภาษา\n(i18n)', ha='center', va='center', fontsize=7.5, color='#312e81')

    p2 = patches.Circle((62, 70), 5.5, facecolor='#e0e7ff', edgecolor='#4f46e5', linewidth=1.5)
    ax.add_patch(p2)
    ax.text(62, 71.5, '2.0', ha='center', va='center', fontsize=9, weight='bold', color='#3730a3')
    ax.text(62, 68.5, 'เรนเดอร์ SSR\n(Page Ctrler)', ha='center', va='center', fontsize=7.5, color='#312e81')

    p3 = patches.Circle((36, 40), 5.5, facecolor='#e0e7ff', edgecolor='#4f46e5', linewidth=1.5)
    ax.add_patch(p3)
    ax.text(36, 41.5, '3.0', ha='center', va='center', fontsize=9, weight='bold', color='#3730a3')
    ax.text(36, 38.5, 'ส่งมอบข้อมูล\n(Asset Pipe)', ha='center', va='center', fontsize=7.5, color='#312e81')

    p4 = patches.Circle((62, 40), 5.5, facecolor='#e0e7ff', edgecolor='#4f46e5', linewidth=1.5)
    ax.add_patch(p4)
    ax.text(62, 41.5, '4.0', ha='center', va='center', fontsize=9, weight='bold', color='#3730a3')
    ax.text(62, 38.5, 'Proxy แชตบอต\n(Chat API)', ha='center', va='center', fontsize=7.5, color='#312e81')

    # Data Stores
    ds1 = patches.Rectangle((35, 14), 30, 14, facecolor='#fef3c7', edgecolor='#d97706', linewidth=1.2)
    ax.add_patch(ds1)
    ax.text(50, 23, 'D1-D6 คลังข้อมูลไฟล์ JSON & สื่อดิจิทัล', ha='center', va='center', fontsize=8.5, weight='bold', color='#92400e')
    ax.text(50, 18, 'theses (2,044 เรื่อง), programs (23 สาขา)\ncategories, laboratories 360, ทุน PDF', ha='center', va='center', fontsize=7.5, color='#78350f')

    # Flows
    ax.annotate('F1: ร้องขอหน้าเว็บ', xy=(30.5, 70), xytext=(20, 70),
                arrowprops=dict(arrowstyle='->', color='#2563eb', lw=1.2), fontsize=7.5, color='#1d4ed8')
    ax.annotate('F4: ส่งมอบ HTML SSR', xy=(20, 64), xytext=(56.5, 70),
                arrowprops=dict(arrowstyle='->', color='#2563eb', lw=1.2, connectionstyle='arc3,rad=-0.15'), fontsize=7.5, color='#1d4ed8')
    ax.annotate('F5/F6: งานวิจัย/สื่อ 360°', xy=(30.5, 40), xytext=(18, 60),
                arrowprops=dict(arrowstyle='<->', color='#2563eb', lw=1.2), fontsize=7.5, color='#1d4ed8')
    ax.annotate('F7: ถามแชตบอต', xy=(56.5, 40), xytext=(18, 58),
                arrowprops=dict(arrowstyle='->', color='#2563eb', lw=1.2, connectionstyle='arc3,rad=-0.1'), fontsize=7.5, color='#1d4ed8')
    ax.annotate('F8: ส่งคำถาม/รับคำตอบ\n(Bearer Secret)', xy=(80, 27), xytext=(67.5, 40),
                arrowprops=dict(arrowstyle='<->', color='#059669', lw=1.2), fontsize=7.5, color='#065f46')
    ax.annotate('F2/F3', xy=(56.5, 70), xytext=(41.5, 70),
                arrowprops=dict(arrowstyle='->', color='#4f46e5', lw=1.2), fontsize=7.5, color='#4338ca')
    ax.annotate('', xy=(42, 28), xytext=(38, 34.5),
                arrowprops=dict(arrowstyle='<->', color='#d97706', lw=1.2))
    ax.annotate('', xy=(58, 28), xytext=(60, 64.5),
                arrowprops=dict(arrowstyle='<->', color='#d97706', lw=1.2, connectionstyle='arc3,rad=0.1'))
    ax.annotate('คลิกปุ่ม "การเข้าศึกษาต่อ"\n(External Redirection URL)', xy=(11, 36), xytext=(11, 60),
                arrowprops=dict(arrowstyle='->', color='#dc2626', lw=1.5, linestyle=':'), fontsize=7.5, color='#b91c1c', ha='center')
    ax.annotate('Git Push (2FA / Deploy)', xy=(76, 75), xytext=(80, 75),
                arrowprops=dict(arrowstyle='->', color='#475569', lw=1.2), fontsize=7.5, color='#334155')

    plt.tight_layout()
    plt.savefig(IMG_DFD, bbox_inches='tight')
    plt.close()
    print("Saved DFD image:", IMG_DFD)

def generate_arch_image():
    fig, ax = plt.subplots(figsize=(12, 7.5), dpi=220)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Title
    ax.text(50, 96, 'แผนภาพสถาปัตยกรรมระบบและเครือข่าย (System & Network Architecture)', ha='center', va='center', fontsize=14, weight='bold', color='#1e1b4b')
    ax.text(50, 92, 'ระบบเว็บไซต์การศึกษาต่อระดับบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่', ha='center', va='center', fontsize=10, color='#475569')

    # Zones
    # Zone 1: Client
    z1 = patches.FancyBboxPatch((2, 62), 22, 24, boxstyle='round,pad=1', edgecolor='#94a3b8', facecolor='#f8fafc', linewidth=1.2)
    ax.add_patch(z1)
    ax.text(13, 83, 'โซนผู้ใช้งาน (Client Zone)', ha='center', va='center', fontsize=8.5, weight='bold', color='#334155')
    ax.text(13, 73, 'Web Browser Client\n• Three.js WebGL Engine\n• Cascading Accordion\n• Floating Chatbot UI', ha='center', va='center', fontsize=7.5, color='#475569')

    # Zone 2: Edge DMZ
    z2 = patches.FancyBboxPatch((28, 52), 32, 34, boxstyle='round,pad=1', edgecolor='#3b82f6', facecolor='#eff6ff', linewidth=1.2)
    ax.add_patch(z2)
    ax.text(44, 83, 'โซนเครือข่ายขอบและ CDN (DMZ / Edge Zone)', ha='center', va='center', fontsize=8.5, weight='bold', color='#1d4ed8')
    ax.text(44, 70, 'Vercel Global Edge Network\n• WAF & DDoS Protection\n• SSL/TLS 1.3 Termination (Port 443)\n• Global Static Edge Caching\n• Secure HTTP Headers & Cookies', ha='center', va='center', fontsize=7.5, color='#1e40af')

    # Zone 3: App & Storage
    z3 = patches.FancyBboxPatch((64, 48), 34, 38, boxstyle='round,pad=1', edgecolor='#6366f1', facecolor='#f5f3ff', linewidth=1.2)
    ax.add_patch(z3)
    ax.text(81, 83, 'โซนแอปพลิเคชันไร้เซิร์ฟเวอร์ (Serverless Zone)', ha='center', va='center', fontsize=8.5, weight='bold', color='#4338ca')
    ax.text(81, 68, 'Node.js Express.js Runtime (SSR)\n• i18n Localization Engine\n• EJS Template Rendering\n• Chatbot Backend Proxy Handler\n\nFlat JSON Storage (Stateless)\n• programs, theses (2,044), labs 360°', ha='center', va='center', fontsize=7.5, color='#3730a3')

    # Zone 4: External Services
    z4 = patches.FancyBboxPatch((2, 10), 45, 34, boxstyle='round,pad=1', edgecolor='#10b981', facecolor='#ecfdf5', linewidth=1.2)
    ax.add_patch(z4)
    ax.text(24.5, 41, 'โซนบริการภายนอก มช. (External Services Zone)', ha='center', va='center', fontsize=8.5, weight='bold', color='#065f46')
    ax.text(13, 26, 'CMU Reg GPAS\nระบบรับสมัครสำนักทะเบียน\nadmission.reg.cmu.ac.th\n(External Redirect)', ha='center', va='center', fontsize=7.5, color='#047857')
    ax.text(35, 26, 'CMU Chatgen AI\nแพลตฟอร์ม AI มช.\nchatgen.scmc.cmu.ac.th\n(Bearer Token API)', ha='center', va='center', fontsize=7.5, color='#047857')

    # Zone 5: Management
    z5 = patches.FancyBboxPatch((55, 10), 43, 34, boxstyle='round,pad=1', edgecolor='#f59e0b', facecolor='#fffbeb', linewidth=1.2)
    ax.add_patch(z5)
    ax.text(76.5, 41, 'โซนควบคุมและบริหารจัดการ (Management Zone)', ha='center', va='center', fontsize=8.5, weight='bold', color='#92400e')
    ax.text(76.5, 25, 'GitHub Repository + 2FA Authentication\n• Protected Main Branch\n• Automated CI/CD Webhook to Vercel\n• Encrypted Environment Secrets (AES-256)', ha='center', va='center', fontsize=7.5, color='#78350f')

    # Connecting Arrows
    ax.annotate('HTTPS (Port 443)', xy=(28, 74), xytext=(24, 74),
                arrowprops=dict(arrowstyle='<->', color='#2563eb', lw=1.5), fontsize=8, color='#1d4ed8')
    ax.annotate('SSR Request / Edge Routing', xy=(64, 70), xytext=(60, 70),
                arrowprops=dict(arrowstyle='<->', color='#4f46e5', lw=1.5), fontsize=8, color='#4338ca')
    ax.annotate('คลิกปุ่ม "การเข้าศึกษาต่อ"', xy=(13, 44), xytext=(13, 62),
                arrowprops=dict(arrowstyle='->', color='#dc2626', lw=1.5, linestyle=':'), fontsize=8, color='#dc2626', ha='center')
    ax.annotate('Secure API Call\n(CHATGEN_API_KEY)', xy=(45, 26), xytext=(64, 52),
                arrowprops=dict(arrowstyle='<->', color='#059669', lw=1.5), fontsize=8, color='#059669')
    ax.annotate('Automated Deploy Webhook', xy=(60, 52), xytext=(76.5, 44),
                arrowprops=dict(arrowstyle='->', color='#d97706', lw=1.5), fontsize=8, color='#b45309')

    plt.tight_layout()
    plt.savefig(IMG_ARCH, bbox_inches='tight')
    plt.close()
    print("Saved Architecture image:", IMG_ARCH)


# =========================================================================
# 2. FILL ENG-PDPA-F06 DOCX
# =========================================================================
def fill_f06():
    doc = docx.Document(SRC_F06)

    # Table 0: Replace "ฟอร์มเปล่า" with "ฉบับสมบูรณ์"
    t0 = doc.tables[0]
    t0.rows[0].cells[1].text = "รหัสเอกสาร ENG-PDPA-F06\nเวอร์ชัน 1.0\nฉบับสมบูรณ์"

    # Table 2: General info
    t2 = doc.tables[2]
    t2.rows[0].cells[1].text = "ระบบเว็บไซต์การศึกษาต่อระดับบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่ (cmu-eng-graduate-node)"
    t2.rows[1].cells[1].text = "ทีมพัฒนาระบบสารสนเทศบัณฑิตศึกษา / คณบดีคณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่"
    t2.rows[2].cells[1].text = "24 พฤศจิกายน 2569 / รอบทบทวนทุก 12 เดือน (ประจำปี)"

    # Paragraphs P7 - P11, P14 - P16
    replacements = {
        "ผู้ใช้ทั่วไป: ..............................................................................................":
            "ผู้ใช้ทั่วไป: เข้าถึงข้อมูลสาธารณะ (หลักสูตร 23 สาขา, วิทยานิพนธ์ 2,044 เรื่อง, ประกาศทุน, ทัวร์แล็บ 360°) โดยไม่ต้องลงทะเบียนหรือยืนยันตัวตน (Anonymous Public Access) เพื่อความสะดวกในการเข้าถึงข้อมูลการศึกษา",
        "ผู้ดูแลระบบและผู้ให้บริการ: .......................................................................":
            "ผู้ดูแลระบบและผู้พัฒนา: ยืนยันตัวตนผ่านบัญชี GitHub พร้อมเปิดใช้งานการยืนยันตัวตนแบบสองปัจจัย (Two-Factor Authentication: 2FA) และเข้าถึง Vercel Dashboard ผ่านช่องทาง 2FA",
        "บัญชีภายในระบบ (ถ้ามี): ................................................................................":
            "บัญชีภายในระบบ (ถ้ามี): - (ไม่มีระบบบัญชีผู้ใช้ภายใน / สถาปัตยกรรมไร้ฐานข้อมูลผู้ใช้ ไม่มีการจัดเก็บรหัสผ่านหรือข้อมูลส่วนบุคคลในระบบ)",
        "การบันทึก: ..............................................................................................":
            "การบันทึก: ระบบบันทึก Web Request Access Logs ผ่านโครงสร้างพื้นฐาน Vercel Edge Serverless (บันทึก IP, Timestamp, HTTP Method, Request Path) เก็บรักษา 30 วันเพื่อความมั่นคงปลอดภัย",
        "การส่งออกข้อมูล: ........................................................................................":
            "การส่งออกข้อมูล: อนุญาตให้ดาวน์โหลดเฉพาะเอกสารสาธารณะ ได้แก่ ไฟล์ประกาศทุนการศึกษา PDF (CMUGS, TARA) และไฟล์ภาพพาโนรามา 360° เท่านั้น",
        "ผู้ดูแลระบบกำหนดสิทธิ์ตามตาราง RBAC ภายใน ........ วันทำการ และบันทึกในทะเบียนสิทธิ์":
            "ผู้ดูแลระบบกำหนดสิทธิ์ตามตาราง RBAC ภายใน 3 วันทำการ และบันทึกในทะเบียนสิทธิ์",
        "ยกเลิกสิทธิ์ภายใน ........ วันทำการเมื่อพ้นสภาพหรือย้ายหน้าที่":
            "ยกเลิกสิทธิ์ภายใน 1 วันทำการเมื่อพ้นสภาพหรือย้ายหน้าที่",
        "ทบทวนสิทธิ์ทั้งหมดทุก ........ เดือน โดย DPO ตรวจและลงนามผลการทบทวน":
            "ทบทวนสิทธิ์ทั้งหมดทุก 6 เดือน โดย DPO ตรวจและลงนามผลการทบทวน",
    }
    for p in doc.paragraphs:
        txt = p.text.strip()
        for k, v in replacements.items():
            if k in txt or txt in k:
                p.text = v
                break

    # Table 3: RBAC table
    # r0: c0=[บทบาท] | c1=[ข้อมูลโปรไฟล์] | c2=[แม่แบบใบหน้า] | c3=[รายงานเข้า-ออก] | c4=[ตั้งค่าระบบ]
    t3 = doc.tables[3]
    rbac_data = [
        # (r_idx, c1, c2, c3, c4)
        (1, "อ่าน (เฉพาะข้อมูลสาธารณะ)", "-", "-", "-"),
        (2, "อ่าน / เสนอปรับปรุงแล็บ", "-", "-", "-"),
        (3, "อ่านข้อมูลหลักสูตร/ทุน", "-", "-", "-"),
        (4, "อ่าน / เขียน / เผยแพร่", "-", "อ่าน Serverless Logs", "จัดการ Secret & Deploy"),
        (5, "อ่าน (เพื่อการตรวจสอบ)", "-", "อ่านรายงานระบบ", "ตรวจสอบนโยบายความปลอดภัย"),
        (6, "Edge Caching (Vercel)", "-", "เก็บบันทึก Serverless Log", "เข้ารหัส Config At-Rest"),
    ]
    for r_idx, c1, c2, c3, c4 in rbac_data:
        t3.rows[r_idx].cells[1].text = c1
        t3.rows[r_idx].cells[2].text = c2
        t3.rows[r_idx].cells[3].text = c3
        t3.rows[r_idx].cells[4].text = c4

    # Table 4: Retention Table
    t4 = doc.tables[4]
    retention_data = [
        (1, "- (ไม่มีการจัดเก็บ)", "-", "-", "-"),
        (2, "- (ไม่มีการจัดเก็บ)", "-", "-", "-"),
        (3, "- (ไม่มีการเชื่อมต่อ IdP)", "-", "-", "-"),
        (4, "- (ไม่มีการจัดเก็บ)", "-", "-", "-"),
        (5, "30 วัน", "ประโยชน์โดยชอบด้วยกฎหมาย & Cyber Watch", "หมุนเวียนลบอัตโนมัติ (Vercel Auto-purge)", "ผู้ให้บริการ Cloud (Vercel) / ผู้ดูแลระบบ"),
        (6, "ตลอดอายุระบบ", "ความต่อเนื่องในการปฏิบัติงาน & กู้คืน", "ลบประวัติ Version บน Git Repository", "ทีมพัฒนาระบบสารสนเทศบัณฑิตศึกษา"),
        (7, "- (ไม่มีข้อมูลความยินยอม)", "-", "-", "-"),
    ]
    for r_idx, c1, c2, c3, c4 in retention_data:
        t4.rows[r_idx].cells[1].text = c1
        t4.rows[r_idx].cells[2].text = c2
        t4.rows[r_idx].cells[3].text = c3
        t4.rows[r_idx].cells[4].text = c4

    # Add extra rows to Table 4 for system-specific assets
    extra_retention = [
        ("ข้อมูลหลักสูตรและวิทยานิพนธ์ (JSON)", "ตลอดอายุหลักสูตร", "ภารกิจเพื่อประโยชน์สาธารณะและการศึกษา", "ปรับปรุงข้อมูลทับไฟล์เดิมผ่าน Git", "งานบริการการศึกษา คณะวิศวะ มช."),
        ("ไฟล์ประกาศทุนการศึกษา (PDF)", "1 ปีการศึกษา", "ภารกิจประชาสัมพันธ์และสนับสนุนทุน", "ลบไฟล์เก่าออกจากระบบจัดเก็บ", "งานบริการการศึกษาและวิจัย"),
        ("ภาพพาโนรามาห้องปฏิบัติการ 360°", "ตลอดอายุการเปิดใช้แล็บ", "สื่อประชาสัมพันธ์สภาพแวดล้อมวิชาการ", "ลบไฟล์ภาพเมื่อปรับปรุงห้องแล็บ", "ภาควิชาเจ้าของห้องปฏิบัติการ"),
        ("คุกกี้จดจำภาษา (Locale Cookie)", "1 ปี", "ความจำเป็นทางเทคนิค (Strictly Necessary)", "เบราว์เซอร์ผู้ใช้ลบอัตโนมัติ", "เบราว์เซอร์ผู้ใช้งาน (Client)"),
    ]
    for name, dur, reason, method, resp in extra_retention:
        row = t4.add_row()
        row.cells[0].text = name
        row.cells[1].text = dur
        row.cells[2].text = reason
        row.cells[3].text = method
        row.cells[4].text = resp

    # Table 5: Document revision history
    t5 = doc.tables[5]
    t5.rows[1].cells[0].text = "1.0"
    t5.rows[1].cells[1].text = "24 พ.ย. 2569"
    t5.rows[1].cells[2].text = "จัดทำเอกสารนโยบายการควบคุมการเข้าถึงและการเก็บรักษาข้อมูลส่วนบุคคล ฉบับเริ่มต้น"
    t5.rows[1].cells[3].text = "ทีมพัฒนาระบบสารสนเทศ"

    # Table 6: Signatures
    t6 = doc.tables[6]
    t6.rows[0].cells[0].text = "ผู้จัดทำ\n...........................................................\n( ทีมพัฒนาระบบสารสนเทศบัณฑิตศึกษา )\nวันที่ 24 / 11 / 2569"
    t6.rows[0].cells[1].text = "ผู้อนุมัติ\n...........................................................\n( คณบดีคณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่ )\nวันที่ 24 / 11 / 2569"

    doc.save(OUT_F06)
    print("Saved filled F06 to:", OUT_F06)


# =========================================================================
# 3. FILL ENG-PDPA-F02 DOCX
# =========================================================================
def fill_f02():
    doc = docx.Document(SRC_F02)

    # Table 0: Header
    t0 = doc.tables[0]
    t0.rows[0].cells[1].text = "รหัสเอกสาร ENG-PDPA-F02\nเวอร์ชัน 1.0\nฉบับสมบูรณ์"

    # Table 2: General info
    t2 = doc.tables[2]
    t2.rows[0].cells[1].text = "ระบบเว็บไซต์การศึกษาต่อระดับบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่ (cmu-eng-graduate-node)"
    t2.rows[1].cells[1].text = "เวอร์ชัน 1.0.0 / วันที่ 24 พฤศจิกายน 2569"
    t2.rows[2].cells[1].text = "ทีมพัฒนาระบบสารสนเทศบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มช."
    t2.rows[3].cells[1].text = "Vercel Edge Network (Global Edge Serverless Infrastructure) เชื่อมโยง CDN ภาคพื้นเอเชียตะวันออกเฉียงใต้ (สิงคโปร์)"
    t2.rows[4].cells[1].text = "- (ไม่มีการประมวลผลข้อมูลส่วนบุคคลอ่อนไหว (Sensitive Data) ข้อมูลทั้งหมดเป็นข้อมูลหลักสูตรและวิทยานิพนธ์สาธารณะ)"

    # Table 3: CMU Account Auth
    t3 = doc.tables[3]
    t3.rows[0].cells[1].text = "☐ CMU Account (OAuth 2.0 Authorization Code)   ☐ CMU Account (SAML)   ☐ บัญชีภายในระบบ   ☒ อื่น ๆ : ไม่ต้องยืนยันตัวตน (Anonymous Public Access) สำหรับผู้เยี่ยมชมทั่วไปเพื่อความสะดวกรวดเร็วในการเข้าถึงข้อมูลการศึกษา"
    t3.rows[1].cells[1].text = "- (ระบบเปิดสาธารณะ ไม่มีการจัดเก็บข้อมูลส่วนบุคคลของผู้ใช้งาน)"
    t3.rows[2].cells[1].text = "- (การสมัครเรียนจะเชื่อมโยงภายนอกไปยังระบบสำนักทะเบียน มช. https://admission.reg.cmu.ac.th/gpas/ โดยตรง)"
    t3.rows[3].cells[1].text = "-"
    t3.rows[4].cells[1].text = "☒ บังคับสำหรับผู้ดูแลระบบ (ผ่าน GitHub 2FA และ Vercel 2FA ในการ Deploy Code)   ☐ บังคับสำหรับผู้ใช้ทั่วไป   ☐ ไม่ใช้"
    t3.rows[5].cells[1].text = "ใช้คุกกี้จดจำภาษา (Locale Cookie: locale=th|en) อายุ 1 ปี กำหนดค่า httpOnly: true, sameSite: 'lax', path: '/' เพื่อจดจำภาษาที่เลือกใช้งานเท่านั้น"
    t3.rows[6].cells[1].text = "ผู้ใช้งานภายนอกได้รับสิทธิ์อ่านข้อมูลสาธารณะ (Public Read-Only) อัตโนมัติ"
    t3.rows[7].cells[1].text = "สามารถเข้าชมข้อมูลหลักสูตร งานวิจัย ทุนการศึกษา และทัวร์ห้องปฏิบัติการ 360° ได้ตามปกติโดยไม่มีข้อจำกัด"

    # Table 4: Request steps
    t4 = doc.tables[4]
    steps_data = [
        (1, "ผู้ใช้ทั่วไป", "เข้าสู่หน้าเว็บไซต์หลักผ่านโปรแกรมเบราว์เซอร์", "HTTP GET Request + Cookie: locale (ถ้ามี)"),
        (2, "ระบบ (Express SSR)", "ตรวจสอบภาษาและประมวลผลเรนเดอร์หน้าเว็บ (Server-Side Rendering)", "HTML Page + Header คุกกี้ภาษา"),
        (3, "ผู้ใช้ทั่วไป", "ค้นหาข้อมูลวิทยานิพนธ์ หรือคลิกดูตัวอย่างห้องปฏิบัติการ 360°", "คำค้นหา (Search Query), รหัสคีย์เวิร์ด (Level 1/2)"),
        (4, "ระบบ (Client/Edge)", "ส่งมอบชุดข้อมูล JSON และภาพ 360° เพื่อประมวลผลในเบราว์เซอร์", "theses.json (2,044 เรื่อง), categories.json, ภาพ 360°"),
        (5, "ผู้ใช้ทั่วไป", "ส่งคำถามผ่าน AI Chatbot Widget (ถ้าใช้งาน)", "ข้อความสอบถาม (User Message String)"),
        (6, "ระบบ (Proxy API)", "ส่งต่อไปยัง CMU Chatgen API และส่งคำตอบกลับสู่ผู้ใช้", "Payload ข้อความ + คำตอบจาก AI (Polar Model)"),
    ]
    for r_idx, actor, desc, data_sent in steps_data:
        t4.rows[r_idx].cells[1].text = actor
        t4.rows[r_idx].cells[2].text = desc
        t4.rows[r_idx].cells[3].text = data_sent

    # Table 5: DFD Level 1 Diagram Image
    t5 = doc.tables[5]
    c5 = t5.rows[0].cells[0]
    c5.text = "" # clear placeholder text
    p5 = c5.paragraphs[0]
    p5.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run5 = p5.add_run()
    run5.add_picture(IMG_DFD, width=Inches(6.2))
    p5_desc = c5.add_paragraph("รูปภาพ: แผนภาพการไหลของข้อมูลระดับ 1 (DFD Level 1) ระบบเว็บไซต์การศึกษาต่อระดับบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มช.")
    p5_desc.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Table 6: Data Flow Inventory F1 - F8
    t6 = doc.tables[6]
    flow_data = [
        (1, "ผู้ใช้งาน (User) → ระบบ (i18n Middleware)", "คำร้องขอหน้าเว็บ (URL Path), ภาษาที่ต้องการ (?lang=th|en), ค่าคุกกี้ locale", "ข้อมูลการตั้งค่าระบบ (Configuration)", "HTTPS / TLS 1.3"),
        (2, "ระบบ (i18n) ↔ เบราว์เซอร์คุกกี้ / i18n Dictionary", "ค่าภาษาที่บันทึก (th หรือ en), คำแปล UI ตามพจนานุกรม", "ข้อมูลการตั้งค่าระบบ", "Memory Read / HTTP Set-Cookie (httpOnly, sameSite: lax)"),
        (3, "ระบบ (Page Controller) ↔ ข้อมูลหลักสูตร/แล็บ", "โครงสร้างหลักสูตร 23 สาขา, แผนการเรียน, ค่าเทอม, ข้อมูลห้องแล็บ 360°", "ข้อมูลการศึกษาและวิชาการสาธารณะ", "File System Read (Serverless In-Memory Cache)"),
        (4, "ระบบ (Express.js) → ผู้ใช้งาน (User)", "โครงสร้างหน้าเว็บ EJS ที่เรนเดอร์สำเร็จ (HTML/CSS/JS)", "ข้อมูลสาธารณะ (Public Web Content)", "HTTPS / TLS 1.3 (Vercel Edge Delivery)"),
        (5, "ผู้ใช้งาน (User) → แหล่งข้อมูลสถิติ (Static Assets)", "การเรียกไฟล์ /data/theses.json, /data/categories.json, ภาพแล็บ 360°", "คำร้องขอทรัพยากรคงที่ (Asset Requests)", "HTTPS / TLS 1.3"),
        (6, "แหล่งข้อมูลสถิติ → ผู้ใช้งาน (User)", "รายการวิทยานิพนธ์ 2,044 เรื่อง, หมวดหมู่คำสำคัญ, ภาพ 360°, ไฟล์ PDF ทุน", "ข้อมูลวิชาการสาธารณะ (ไม่มีข้อมูลอ่อนไหว)", "HTTPS / Content-Type: application/json / Cache-Control: max-age=3600"),
        (7, "ผู้ใช้งาน (User) → Chatbot Proxy API", "ข้อความคำถามของผู้ใช้งาน (จำกัดไม่เกิน 1,000 ตัวอักษร)", "ข้อความสนทนาทั่วไป (Non-PII Query)", "HTTPS POST / JSON Body Payload"),
        (8, "Chatbot Proxy API ↔ CMU Chatgen API", "ข้อความคำถาม + รหัสคอลเลกชัน + คำตอบของโมเดล Polar", "ข้อมูลสนทนาและกุญแจระบบ", "HTTPS POST / Authorization: Bearer CHATGEN_API_KEY (Server-side)"),
    ]
    for r_idx, from_to, data_flow, data_type, proto in flow_data:
        t6.rows[r_idx].cells[1].text = from_to
        t6.rows[r_idx].cells[2].text = data_flow
        t6.rows[r_idx].cells[3].text = data_type
        t6.rows[r_idx].cells[4].text = proto

    # Table 7: Architecture Diagram Image
    t7 = doc.tables[7]
    c7 = t7.rows[0].cells[0]
    c7.text = "" # clear placeholder
    p7 = c7.paragraphs[0]
    p7.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run7 = p7.add_run()
    run7.add_picture(IMG_ARCH, width=Inches(6.2))
    p7_desc = c7.add_paragraph("รูปภาพ: แผนภาพสถาปัตยกรรมระบบและเครือข่าย (System & Network Architecture) ระบบเว็บไซต์การศึกษาต่อระดับบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มช.")
    p7_desc.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Table 8: Architecture components
    t8 = doc.tables[8]
    comp_data = [
        (1, "ป้องกันการโจมตี DDoS, ตรวจสอบ Header, จัดการ SSL/TLS Certificate และแคชไฟล์คงที่", "Vercel Global Edge Network / Cloudflare Infrastructure", "แคชไฟล์ HTML, CSS, JavaScript, JSON, รูปภาพ 360°"),
        (2, "ประมวลผล Server-Side Rendering (SSR) จัดการภาษา i18n และเป็น Proxy ให้ Chatbot API", "Node.js (>= 18.0.0), Express.js 5.3.0, EJS Template Engine", "ไม่เก็บข้อมูลถาวร (Stateless Serverless Execution)"),
        (3, "ส่งมอบชุดข้อมูล JSON วิทยานิพนธ์ และไฟล์ภาพพาโนรามาห้องแล็บ 360°", "Vercel Static Asset Pipeline / CDN Edge Delivery", "theses.json (2,044 เรื่อง), categories.json, ภาพ 360°"),
        (4, "จัดเก็บชุดข้อมูลหลักสูตร 23 สาขา และพจนานุกรมคำแปลภาษา", "Flat JSON Files (programs.json, laboratories.json, i18n.json)", "ข้อมูลหลักสูตร ค่าเทอม และคำแปล UI สองภาษา"),
        (5, "จัดเก็บกุญแจเชื่อมต่อบริการ AI ภายนอกอย่างปลอดภัย", "Vercel Environment Variables Console (AES-256 Encrypted)", "CHATGEN_API_KEY, System Configuration"),
        (6, "ช่องทางควบคุมการปรับใช้ซอร์สโค้ดและบริหารเวอร์ชันระบบ", "GitHub Version Control (Protected Branches + 2FA)", "ประวัติการแก้ไขซอร์สโค้ด (Git History), Deployment Artifacts"),
    ]
    for r_idx, duty, os_sw, stored_data in comp_data:
        t8.rows[r_idx].cells[1].text = duty
        t8.rows[r_idx].cells[2].text = os_sw
        t8.rows[r_idx].cells[3].text = stored_data

    # Paragraphs P11 - P14 in Section 5.2
    arch_replacements = {
        "โซนผู้ใช้/อุปกรณ์: ................................................................................":
            "โซนผู้ใช้/อุปกรณ์: การเชื่อมต่อจากอุปกรณ์ของผู้ใช้ภายนอกผ่านเครือข่ายอินเทอร์เน็ตสาธารณะ ต้องสื่อสารผ่านโพรโทคอลเข้ารหัส HTTPS (TLS 1.3) ที่พอร์ต 443 เท่านั้น",
        "โซนเครือข่ายที่เปิดจาก Internet (DMZ): ......................................................":
            "โซนเครือข่ายที่เปิดจาก Internet (DMZ): Vercel Edge Network ทำหน้าที่เป็นด่านหน้าคัดกรองภัยคุกคาม (DDoS Mitigation, WAF) และเสิร์ฟ Static Assets จาก Edge Cache ทั่วโลก",
        "โซนแอปพลิเคชัน / โซนข้อมูล: ..................................................................":
            "โซนแอปพลิเคชัน / โซนข้อมูล: ทำงานในสภาวะแวดล้อม Serverless Execution ที่ถูกแยกส่วน (Isolated Execution) ไม่มี Port ภายในถูกเปิดทิ้งไว้สู่สาธารณะ",
        "ช่องทางดูแลระบบและผู้ให้บริการภายนอก: ......................................................":
            "ช่องทางดูแลระบบและผู้ให้บริการภายนอก: ผู้ดูแลระบบและนักพัฒนาเข้าถึงระบบผ่าน GitHub Repository ที่เปิดใช้ 2FA และบริหารจัดการคอนฟิกผ่าน Vercel Dashboard ผ่านช่องทางที่มีการยืนยันตัวตนระดับสูง",
    }
    for p in doc.paragraphs:
        txt = p.text.strip()
        for k, v in arch_replacements.items():
            if k in txt or txt in k:
                p.text = v
                break

    # Table 9: Signatures
    t9 = doc.tables[9]
    t9.rows[0].cells[0].text = "ผู้จัดทำ\n...........................................................\n( ทีมพัฒนาระบบสารสนเทศบัณฑิตศึกษา )\nวันที่ 24 / 11 / 2569"
    t9.rows[0].cells[1].text = "ผู้ตรวจสอบ\n...........................................................\n( รองคณบดีฝ่ายเทคโนโลยีสารสนเทศ คณะวิศวะ มช. )\nวันที่ 24 / 11 / 2569"

    doc.save(OUT_F02)
    print("Saved filled F02 to:", OUT_F02)


if __name__ == "__main__":
    generate_dfd_image()
    generate_arch_image()
    fill_f06()
    fill_f02()
    print("ALL DONE SUCCESSFULLY!")
