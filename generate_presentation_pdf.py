import os
import base64
import subprocess

def to_base64(filepath):
    if not os.path.exists(filepath):
        print(f"Warning: File not found: {filepath}")
        return ""
    ext = os.path.splitext(filepath)[1].lower()
    mime = "image/jpeg" if ext in [".jpg", ".jpeg"] else "image/png"
    with open(filepath, "rb") as f:
        data = base64.b64encode(f.read()).decode("utf-8")
    return f"data:{mime};base64,{data}"

def main():
    base_dir = r"d:\grad_eng"
    assets_dir = os.path.join(base_dir, "presentation_assets")
    
    img_logo = to_base64(os.path.join(base_dir, "public", "images", "logo.png"))
    img_polar = to_base64(os.path.join(base_dir, "public", "images", "polar.jpg"))
    img_home = to_base64(os.path.join(assets_dir, "01_home.png"))
    img_programs = to_base64(os.path.join(assets_dir, "02_programs.png"))
    img_prog_detail = to_base64(os.path.join(assets_dir, "03_program_detail.png"))
    img_research = to_base64(os.path.join(assets_dir, "04_research.png"))
    img_scholarships = to_base64(os.path.join(assets_dir, "05_scholarships.png"))
    img_laboratory = to_base64(os.path.join(assets_dir, "06_laboratory.png"))
    img_chatbot = to_base64(os.path.join(assets_dir, "07_chatbot.png"))

    html_content = f"""<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<title>CMU Engineering Graduate Studies Presentation</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&family=Prompt:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<style>
  @page {{
    size: 297mm 210mm; /* A4 Landscape */
    margin: 0;
  }}
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }}
  body {{
    font-family: 'Prompt', 'Plus Jakarta Sans', sans-serif;
    background: #0f172a;
    color: #1e293b;
    -webkit-font-smoothing: antialiased;
  }}
  .slide {{
    width: 297mm;
    height: 210mm;
    page-break-after: always;
    position: relative;
    background: #ffffff;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }}
  .slide:last-child {{
    page-break-after: auto;
  }}

  /* Top Bar Header */
  .slide-header {{
    height: 18mm;
    background: linear-gradient(135deg, #4e488f 0%, #6861ac 50%, #7d75c7 100%);
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 16mm;
    box-shadow: 0 3px 10px rgba(0,0,0,0.12);
  }}
  .header-brand {{
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .header-logo {{
    width: 32px;
    height: 32px;
    background: #ffffff;
    border-radius: 8px;
    padding: 3px;
    object-fit: contain;
  }}
  .header-title-text {{
    font-size: 13pt;
    font-weight: 700;
    letter-spacing: -0.3px;
  }}
  .header-subtitle-text {{
    font-size: 8.5pt;
    opacity: 0.88;
    font-weight: 400;
  }}
  .header-page-badge {{
    background: rgba(255,255,255,0.18);
    border: 1px solid rgba(255,255,255,0.3);
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 9pt;
    font-weight: 600;
    display: flex;
    align-items: center;
    gap: 6px;
  }}

  /* Slide Body (Split 2 Columns) */
  .slide-body {{
    flex: 1;
    display: grid;
    grid-template-columns: 1.45fr 1fr;
    gap: 12mm;
    padding: 10mm 16mm 10mm 16mm;
    background: #f8fafc;
    overflow: hidden;
  }}

  /* Left: Browser Mockup Frame */
  .browser-frame {{
    background: #ffffff;
    border-radius: 12px;
    box-shadow: 0 10px 25px rgba(15, 23, 42, 0.08), 0 1px 3px rgba(0,0,0,0.05);
    border: 1.5px solid #e2e8f0;
    display: flex;
    flex-direction: column;
    overflow: hidden;
    height: 100%;
  }}
  .browser-topbar {{
    height: 30px;
    background: #f1f5f9;
    border-bottom: 1px solid #e2e8f0;
    display: flex;
    align-items: center;
    padding: 0 12px;
    gap: 10px;
  }}
  .browser-dots {{
    display: flex;
    gap: 6px;
  }}
  .browser-dot {{
    width: 10px;
    height: 10px;
    border-radius: 50%;
  }}
  .dot-red {{ background: #ef4444; }}
  .dot-yellow {{ background: #f59e0b; }}
  .dot-green {{ background: #10b981; }}
  .browser-url {{
    flex: 1;
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    height: 20px;
    display: flex;
    align-items: center;
    padding: 0 10px;
    font-size: 8pt;
    color: #475569;
    font-family: 'Plus Jakarta Sans', monospace;
  }}
  .browser-content {{
    flex: 1;
    overflow: hidden;
    position: relative;
    background: #ffffff;
    display: flex;
    align-items: flex-start;
  }}
  .browser-img {{
    width: 100%;
    height: auto;
    object-fit: cover;
    object-position: top;
    display: block;
  }}

  /* Right: Info Column */
  .slide-info {{
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 4mm 0;
  }}
  .info-top {{
    display: flex;
    flex-direction: column;
    gap: 8px;
  }}
  .tag-pill {{
    align-self: flex-start;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #ede9fe;
    color: #5b21b6;
    border: 1px solid #ddd6fe;
    padding: 4px 10px;
    border-radius: 9999px;
    font-size: 8.5pt;
    font-weight: 700;
  }}
  .slide-main-title {{
    font-size: 17pt;
    font-weight: 800;
    color: #1e1b4b;
    line-height: 1.25;
  }}
  .slide-desc {{
    font-size: 9.5pt;
    color: #475569;
    line-height: 1.55;
    margin-top: 2px;
  }}

  /* Highlight Feature List */
  .features-list {{
    list-style: none;
    display: flex;
    flex-direction: column;
    gap: 9px;
    margin-top: 6px;
  }}
  .feature-item {{
    display: flex;
    align-items: flex-start;
    gap: 9px;
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 8px 12px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.03);
  }}
  .feature-icon {{
    width: 22px;
    height: 22px;
    border-radius: 6px;
    background: #f3f0ff;
    color: #6861ac;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 10pt;
    font-weight: 800;
    flex-shrink: 0;
    margin-top: 1px;
  }}
  .feature-text {{
    font-size: 8.5pt;
    color: #334155;
    line-height: 1.4;
  }}
  .feature-text strong {{
    color: #1e1b4b;
    font-weight: 700;
  }}

  /* Bottom Card / Metrics in Right Column */
  .metric-card {{
    background: linear-gradient(135deg, #f8fafc 0%, #ede9fe 100%);
    border: 1px solid #c7d2fe;
    border-radius: 10px;
    padding: 10px 14px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 8px;
  }}
  .metric-val {{
    font-size: 15pt;
    font-weight: 800;
    color: #4338ca;
  }}
  .metric-label {{
    font-size: 8pt;
    color: #64748b;
    font-weight: 600;
  }}

  /* Slide Footer */
  .slide-footer {{
    height: 10mm;
    background: #ffffff;
    border-top: 1px solid #e2e8f0;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 16mm;
    font-size: 8pt;
    color: #94a3b8;
  }}
  .footer-left {{
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .footer-dot {{
    width: 4px;
    height: 4px;
    background: #94a3b8;
    border-radius: 50%;
  }}

  /* COVER SLIDE SPECIAL STYLES */
  .slide-cover {{
    background: linear-gradient(135deg, #1e1b4b 0%, #312e81 40%, #4e488f 75%, #6861ac 100%);
    color: #ffffff;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 20mm;
  }}
  .cover-card {{
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(12px);
    border: 1.5px solid rgba(255, 255, 255, 0.2);
    border-radius: 24px;
    padding: 16mm 20mm;
    max-width: 240mm;
    box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.35);
  }}
  .cover-logos {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 20px;
    margin-bottom: 8mm;
  }}
  .cover-cmu-logo {{
    height: 65px;
    background: #ffffff;
    padding: 6px;
    border-radius: 14px;
  }}
  .cover-polar-logo {{
    height: 65px;
    width: 65px;
    border-radius: 50%;
    border: 3px solid #ffffff;
    object-fit: cover;
  }}
  .cover-badge {{
    display: inline-block;
    background: rgba(255, 255, 255, 0.18);
    border: 1px solid rgba(255, 255, 255, 0.35);
    padding: 5px 16px;
    border-radius: 9999px;
    font-size: 10pt;
    font-weight: 700;
    letter-spacing: 0.5px;
    margin-bottom: 6mm;
    color: #e0e7ff;
  }}
  .cover-title {{
    font-size: 26pt;
    font-weight: 800;
    line-height: 1.25;
    margin-bottom: 4mm;
    color: #ffffff;
  }}
  .cover-subtitle {{
    font-size: 13pt;
    font-weight: 400;
    color: #c7d2fe;
    margin-bottom: 8mm;
    line-height: 1.4;
  }}
  .cover-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    margin-top: 6mm;
    border-top: 1px solid rgba(255, 255, 255, 0.15);
    padding-top: 6mm;
  }}
  .cover-stat-box {{
    background: rgba(255, 255, 255, 0.08);
    border-radius: 12px;
    padding: 10px;
    border: 1px solid rgba(255, 255, 255, 0.1);
  }}
  .cover-stat-num {{
    font-size: 18pt;
    font-weight: 800;
    color: #a5b4fc;
  }}
  .cover-stat-label {{
    font-size: 8.5pt;
    color: #e0e7ff;
    font-weight: 500;
    margin-top: 2px;
  }}
  .cover-meta {{
    margin-top: 7mm;
    font-size: 8.5pt;
    color: #94a3b8;
    display: flex;
    justify-content: center;
    gap: 20px;
  }}

  /* ARCHITECTURE & SUMMARY SLIDE SPECIAL STYLES */
  .arch-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin-top: 6mm;
  }}
  .arch-card {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 14px;
    box-shadow: 0 4px 6px rgba(0,0,0,0.02);
  }}
  .arch-icon {{
    font-size: 18pt;
    margin-bottom: 8px;
  }}
  .arch-title {{
    font-size: 11pt;
    font-weight: 700;
    color: #1e1b4b;
    margin-bottom: 4px;
  }}
  .arch-desc {{
    font-size: 8pt;
    color: #475569;
    line-height: 1.45;
  }}
</style>
</head>
<body>

  <!-- ==================== SLIDE 1: COVER ==================== -->
  <div class="slide slide-cover">
    <div class="cover-card">
      <div class="cover-logos">
        <img src="{img_logo}" alt="CMU Logo" class="cover-cmu-logo" />
        <img src="{img_polar}" alt="Polar AI" class="cover-polar-logo" />
      </div>
      <div class="cover-badge">GRADUATE STUDIES DIGITAL PLATFORM & AI ASSISTANT</div>
      <h1 class="cover-title">ระบบสารสนเทศและบริการดิจิทัล บัณฑิตศึกษา</h1>
      <h2 class="cover-subtitle">คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่ (Faculty of Engineering, CMU)<br/>พร้อมระบบ AI ผู้ช่วย "น้องพอลล่า AI" (Polar AI) & RAG Knowledge Hub</h2>

      <div class="cover-grid">
        <div class="cover-stat-box">
          <div class="cover-stat-num">23</div>
          <div class="cover-stat-label">หลักสูตร ป.โท - ป.เอก</div>
        </div>
        <div class="cover-stat-box">
          <div class="cover-stat-num">2,044</div>
          <div class="cover-stat-label">คลังวิทยานิพนธ์</div>
        </div>
        <div class="cover-stat-box">
          <div class="cover-stat-num">360°</div>
          <div class="cover-stat-label">ห้องแล็บเสมือนจริง</div>
        </div>
        <div class="cover-stat-box">
          <div class="cover-stat-num">24 / 7</div>
          <div class="cover-stat-label">น้องพอลล่า AI Assistant</div>
        </div>
      </div>

      <div class="cover-meta">
        <span>คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่</span>
        <span>•</span>
        <span>ระบบเวอร์ชัน 2.0 (พฤศจิกายน 2569)</span>
        <span>•</span>
        <span>เทคโนโลยี Node.js Express & Chatgen RAG</span>
      </div>
    </div>
  </div>

  <!-- ==================== SLIDE 2: HOME PAGE ==================== -->
  <div class="slide">
    <div class="slide-header">
      <div class="header-brand">
        <img src="{img_logo}" alt="Logo" class="header-logo" />
        <div>
          <div class="header-title-text">หน้าแรก (Home Page - Portal Overview)</div>
          <div class="header-subtitle-text">ศูนย์รวมการค้นหาหลักสูตร งานวิจัย และทางลัดบริการดิจิทัล</div>
        </div>
      </div>
      <div class="header-page-badge">หน้า 01 / 07</div>
    </div>

    <div class="slide-body">
      <div class="browser-frame">
        <div class="browser-topbar">
          <div class="browser-dots">
            <div class="browser-dot dot-red"></div>
            <div class="browser-dot dot-yellow"></div>
            <div class="browser-dot dot-green"></div>
          </div>
          <div class="browser-url">https://grad.eng.cmu.ac.th/</div>
        </div>
        <div class="browser-content">
          <img src="{img_home}" alt="Home Page" class="browser-img" />
        </div>
      </div>

      <div class="slide-info">
        <div class="info-top">
          <div class="tag-pill">PORTAL ENTRY</div>
          <h2 class="slide-main-title">หน้าแรก: ประตูสู่การศึกษาวิศวกรรมศาสตร์ มช.</h2>
          <p class="slide-desc">
            ออกแบบด้วยแนวคิด Modern Clean & Accessible Interface ให้ผู้สนใจ ผู้สมัคร และนักศึกษาสามารถเข้าถึงข้อมูลได้อย่างรวดเร็ว
          </p>

          <ul class="features-list">
            <li class="feature-item">
              <div class="feature-icon">🔍</div>
              <div class="feature-text"><strong>Instant Smart Search:</strong> ค้นหาหลักสูตรจากชื่อสาขาวิชา หรือภาควิชาได้ทันทีจาก Hero Section</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">🏛️</div>
              <div class="feature-text"><strong>Department Showcase:</strong> แยกหมวดหมู่ 7 ภาควิชาหลัก พร้อมจำนวนหลักสูตรที่เปิดสอน</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">📊</div>
              <div class="feature-text"><strong>Real-time Metrics:</strong> สถิติจำนวนหลักสูตร 23 สาขา และคลังงานวิจัยกว่า 2,044 รายการ</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">🌐</div>
              <div class="feature-text"><strong>Dual-Language (TH / EN):</strong> รองรับการสลับภาษาไทยและอังกฤษได้ทุกหน้าแบบไร้รอยต่อ</div>
            </li>
          </ul>
        </div>

        <div class="metric-card">
          <div>
            <div class="metric-val">100% Responsive</div>
            <div class="metric-label">รองรับ Desktop, Tablet และ Mobile Phone</div>
          </div>
          <div style="font-size: 20pt;">📱 💻</div>
        </div>
      </div>
    </div>

    <div class="slide-footer">
      <div class="footer-left">
        <span>คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่</span>
        <span class="footer-dot"></span>
        <span>Route: /</span>
      </div>
      <div>Page 2 of 10</div>
    </div>
  </div>

  <!-- ==================== SLIDE 3: PROGRAMS DIRECTORY ==================== -->
  <div class="slide">
    <div class="slide-header">
      <div class="header-brand">
        <img src="{img_logo}" alt="Logo" class="header-logo" />
        <div>
          <div class="header-title-text">หน้ารวมหลักสูตร (Graduate Programs Directory)</div>
          <div class="header-subtitle-text">ระบบค้นหาและคัดกรองหลักสูตร ป.โท - ป.เอก แบบละเอียด</div>
        </div>
      </div>
      <div class="header-page-badge">หน้า 02 / 07</div>
    </div>

    <div class="slide-body">
      <div class="browser-frame">
        <div class="browser-topbar">
          <div class="browser-dots">
            <div class="browser-dot dot-red"></div>
            <div class="browser-dot dot-yellow"></div>
            <div class="browser-dot dot-green"></div>
          </div>
          <div class="browser-url">https://grad.eng.cmu.ac.th/programs</div>
        </div>
        <div class="browser-content">
          <img src="{img_programs}" alt="Programs Directory" class="browser-img" />
        </div>
      </div>

      <div class="slide-info">
        <div class="info-top">
          <div class="tag-pill">PROGRAM EXPLORER</div>
          <h2 class="slide-main-title">ระบบสืบค้นและคัดกรอง 23 หลักสูตร</h2>
          <p class="slide-desc">
            ตอบโจทย์ผู้สมัครด้วยฟังก์ชันกรองข้อมูลแบบ Multi-faceted Filters ช่วยให้ค้นหาหลักสูตรที่ตรงกับเงื่อนไขได้อย่างแม่นยำ
          </p>

          <ul class="features-list">
            <li class="feature-item">
              <div class="feature-icon">🎓</div>
              <div class="feature-text"><strong>ระดับปริญญา:</strong> กรองแยก ปริญญาโท (Master's) และ ปริญญาเอก (Doctoral)</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">⏰</div>
              <div class="feature-text"><strong>เวลาเรียนที่ยืดหยุ่น:</strong> ในเวลาราชการ (จันทร์-ศุกร์), นอกเวลาราชการ (เสาร์-อาทิตย์), และภาคค่ำ</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">💰</div>
              <div class="feature-text"><strong>ช่วงค่าธรรมเนียม:</strong> กรองตามงบประมาณ (≤ 30,000 / 30,001–40,000 / > 40,000 บาท/เทอม)</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">📑</div>
              <div class="feature-text"><strong>Dynamic Plan Switching:</strong> สลับดูแผน ก1, ก2 ในการ์ดได้ทันทีโดยไม่ต้องโหลดหน้าใหม่</div>
            </li>
          </ul>
        </div>

        <div class="metric-card">
          <div>
            <div class="metric-val">23 หลักสูตรวิศวกรรม</div>
            <div class="metric-label">วิศวกรรมโยธา, ไฟฟ้า, เครื่องกล, อุตสาหการ, คอมพิวเตอร์ ฯลฯ</div>
          </div>
          <div style="font-size: 20pt;">⚙️</div>
        </div>
      </div>
    </div>

    <div class="slide-footer">
      <div class="footer-left">
        <span>คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่</span>
        <span class="footer-dot"></span>
        <span>Route: /programs</span>
      </div>
      <div>Page 3 of 10</div>
    </div>
  </div>

  <!-- ==================== SLIDE 4: PROGRAM DETAIL ==================== -->
  <div class="slide">
    <div class="slide-header">
      <div class="header-brand">
        <img src="{img_logo}" alt="Logo" class="header-logo" />
        <div>
          <div class="header-title-text">หน้ารายละเอียดหลักสูตร (Program Detail Showcase)</div>
          <div class="header-subtitle-text">ข้อมูลแผนการเรียน ค่าธรรมเนียม คุณสมบัติ และเกณฑ์การรับสมัคร</div>
        </div>
      </div>
      <div class="header-page-badge">หน้า 03 / 07</div>
    </div>

    <div class="slide-body">
      <div class="browser-frame">
        <div class="browser-topbar">
          <div class="browser-dots">
            <div class="browser-dot dot-red"></div>
            <div class="browser-dot dot-yellow"></div>
            <div class="browser-dot dot-green"></div>
          </div>
          <div class="browser-url">https://grad.eng.cmu.ac.th/programs/M.Eng.(Civil%20Engineering)</div>
        </div>
        <div class="browser-content">
          <img src="{img_prog_detail}" alt="Program Detail" class="browser-img" />
        </div>
      </div>

      <div class="slide-info">
        <div class="info-top">
          <div class="tag-pill">CURRICULUM SPECIFICATION</div>
          <h2 class="slide-main-title">รายละเอียดเชิงลึกของแต่ละหลักสูตร</h2>
          <p class="slide-desc">
            แสดงโครงสร้างหลักสูตรอย่างโปร่งใส ครบถ้วน เพื่อให้นักศึกษาเข้าใจเงื่อนไขและวางแผนการเรียนได้อย่างมีประสิทธิภาพ
          </p>

          <ul class="features-list">
            <li class="feature-item">
              <div class="feature-icon">📚</div>
              <div class="feature-text"><strong>แผนการศึกษาแบบครบมิติ:</strong> แสดงจำนวนหน่วยกิตวิทยานิพนธ์, วิชาบังคับ และวิชาเลือก</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">💳</div>
              <div class="feature-text"><strong>โครงสร้างค่าเทอม:</strong> แจกแจงค่าธรรมเนียมต่อภาคการศึกษา และค่าธรรมเนียมแบบเหมาจ่าย</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">📝</div>
              <div class="feature-text"><strong>คุณสมบัติผู้มีสิทธิ์สมัคร:</strong> วุฒิการศึกษาขั้นต่ำ, เกณฑ์คะแนนภาษาอังกฤษ และเงื่อนไขเฉพาะ</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">🔗</div>
              <div class="feature-text"><strong>Direct Link to GPAS:</strong> ปุ่มสมัครเรียนออนไลน์เชื่อมตรงไปยังระบบรับสมัครบัณฑิตวิทยาลัย มช.</div>
            </li>
          </ul>
        </div>

        <div class="metric-card">
          <div>
            <div class="metric-val">เชื่อมต่อ GPAS CMU</div>
            <div class="metric-label">ระบบรับสมัครกลาง มหาวิทยาลัยเชียงใหม่</div>
          </div>
          <div style="font-size: 20pt;">🎓</div>
        </div>
      </div>
    </div>

    <div class="slide-footer">
      <div class="footer-left">
        <span>คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่</span>
        <span class="footer-dot"></span>
        <span>Route: /programs/:code</span>
      </div>
      <div>Page 4 of 10</div>
    </div>
  </div>

  <!-- ==================== SLIDE 5: RESEARCH & THESES ==================== -->
  <div class="slide">
    <div class="slide-header">
      <div class="header-brand">
        <img src="{img_logo}" alt="Logo" class="header-logo" />
        <div>
          <div class="header-title-text">คลังงานวิจัย & วิทยานิพนธ์ (Research & Theses Repository)</div>
          <div class="header-subtitle-text">แหล่งรวบรวมองค์ความรู้และวิทยานิพนธ์กว่า 2,044 รายการ</div>
        </div>
      </div>
      <div class="header-page-badge">หน้า 04 / 07</div>
    </div>

    <div class="slide-body">
      <div class="browser-frame">
        <div class="browser-topbar">
          <div class="browser-dots">
            <div class="browser-dot dot-red"></div>
            <div class="browser-dot dot-yellow"></div>
            <div class="browser-dot dot-green"></div>
          </div>
          <div class="browser-url">https://grad.eng.cmu.ac.th/research</div>
        </div>
        <div class="browser-content">
          <img src="{img_research}" alt="Research" class="browser-img" />
        </div>
      </div>

      <div class="slide-info">
        <div class="info-top">
          <div class="tag-pill">KNOWLEDGE REPOSITORY</div>
          <h2 class="slide-main-title">คลังวิทยานิพนธ์ระดับบัณฑิตศึกษา</h2>
          <p class="slide-desc">
            ศูนย์กลางสืบค้นผลงานวิจัยของคณาจารย์และมหาบัณฑิต/ดุษฎีบัณฑิต ช่วยเป็นแนวทางการทำหัวข้อวิจัยของนักศึกษาใหม่
          </p>

          <ul class="features-list">
            <li class="feature-item">
              <div class="feature-icon">🤖</div>
              <div class="feature-text"><strong>Smart Technology Clusters:</strong> จัดกลุ่มหมวด AI, ยานยนต์ไฟฟ้า (EV), พลังงานสะอาด, และระบบอัจฉริยะ</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">📑</div>
              <div class="feature-text"><strong>Cascading Category Browser:</strong> คลิกลงลึกตามกลุ่มสาขาวิชาและปีการศึกษาได้อย่างรวดเร็ว</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">👨‍🏫</div>
              <div class="feature-text"><strong>Advisor & Author Index:</strong> ระบุชื่อผู้วิจัยและอาจารย์ที่ปรึกษาวิทยานิพนธ์ชัดเจน</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">📥</div>
              <div class="feature-text"><strong>CMU e-Theses Links:</strong> ลิงก์ตรงสู่ระบบคลังวิทยานิพนธ์ฉบับสมบูรณ์ของสำนักหอสมุด มช.</div>
            </li>
          </ul>
        </div>

        <div class="metric-card">
          <div>
            <div class="metric-val">2,044 ผลงานวิจัย</div>
            <div class="metric-label">ครอบคลุมทุกสาขาวิศวกรรมศาสตร์</div>
          </div>
          <div style="font-size: 20pt;">📖</div>
        </div>
      </div>
    </div>

    <div class="slide-footer">
      <div class="footer-left">
        <span>คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่</span>
        <span class="footer-dot"></span>
        <span>Route: /research</span>
      </div>
      <div>Page 5 of 10</div>
    </div>
  </div>

  <!-- ==================== SLIDE 6: SCHOLARSHIPS ==================== -->
  <div class="slide">
    <div class="slide-header">
      <div class="header-brand">
        <img src="{img_logo}" alt="Logo" class="header-logo" />
        <div>
          <div class="header-title-text">ทุนการศึกษาระดับบัณฑิตศึกษา (Scholarships Hub)</div>
          <div class="header-subtitle-text">ศูนย์รวมโอกาสและทุนสนับสนุนการศึกษาและวิจัย</div>
        </div>
      </div>
      <div class="header-page-badge">หน้า 05 / 07</div>
    </div>

    <div class="slide-body">
      <div class="browser-frame">
        <div class="browser-topbar">
          <div class="browser-dots">
            <div class="browser-dot dot-red"></div>
            <div class="browser-dot dot-yellow"></div>
            <div class="browser-dot dot-green"></div>
          </div>
          <div class="browser-url">https://grad.eng.cmu.ac.th/scholarships</div>
        </div>
        <div class="browser-content">
          <img src="{img_scholarships}" alt="Scholarships" class="browser-img" />
        </div>
      </div>

      <div class="slide-info">
        <div class="info-top">
          <div class="tag-pill">FINANCIAL SUPPORT</div>
          <h2 class="slide-main-title">โอกาสทางการศึกษาและทุนวิจัยครบวงจร</h2>
          <p class="slide-desc">
            รวบรวมทุนการศึกษาจากคณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่ และแหล่งทุนภายนอกเพื่อช่วยลดภาระค่าใช้จ่ายของนักศึกษา
          </p>

          <ul class="features-list">
            <li class="feature-item">
              <div class="feature-icon">🏆</div>
              <div class="feature-text"><strong>ทุน TA / RA:</strong> ทุนผู้ช่วยสอน (Teaching Assistant) และทุนผู้ช่วยวิจัย (Research Assistant)</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">🌟</div>
              <div class="feature-text"><strong>ทุน CMUGS:</strong> ทุนสนับสนุนนักศึกษาระดับบัณฑิตศึกษาศักยภาพสูงเพื่อสร้างผลงานตีพิมพ์</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">📋</div>
              <div class="feature-text"><strong>เกณฑ์และคุณสมบัติ:</strong> อธิบายขั้นตอน เงื่อนไข และช่วงเวลาเปิดรับสมัครอย่างชัดเจน</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">📥</div>
              <div class="feature-text"><strong>เอกสารดาวน์โหลด:</strong> ลิงก์ดาวน์โหลดแบบฟอร์มขอรับทุนและประกาศระเบียบคณะ</div>
            </li>
          </ul>
        </div>

        <div class="metric-card">
          <div>
            <div class="metric-val">สนับสนุนตลอดหลักสูตร</div>
            <div class="metric-label">ครอบคลุมทั้งค่าธรรมเนียมและค่าครองชีพ</div>
          </div>
          <div style="font-size: 20pt;">💡</div>
        </div>
      </div>
    </div>

    <div class="slide-footer">
      <div class="footer-left">
        <span>คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่</span>
        <span class="footer-dot"></span>
        <span>Route: /scholarships</span>
      </div>
      <div>Page 6 of 10</div>
    </div>
  </div>

  <!-- ==================== SLIDE 7: VIRTUAL LABORATORY 360 ==================== -->
  <div class="slide">
    <div class="slide-header">
      <div class="header-brand">
        <img src="{img_logo}" alt="Logo" class="header-logo" />
        <div>
          <div class="header-title-text">ห้องแล็บเสมือนจริง (Virtual Laboratory 360°)</div>
          <div class="header-subtitle-text">เยี่ยมชมห้องปฏิบัติการวิจัยและเครื่องมือวิเคราะห์ขั้นสูง</div>
        </div>
      </div>
      <div class="header-page-badge">หน้า 06 / 07</div>
    </div>

    <div class="slide-body">
      <div class="browser-frame">
        <div class="browser-topbar">
          <div class="browser-dots">
            <div class="browser-dot dot-red"></div>
            <div class="browser-dot dot-yellow"></div>
            <div class="browser-dot dot-green"></div>
          </div>
          <div class="browser-url">https://grad.eng.cmu.ac.th/laboratory</div>
        </div>
        <div class="browser-content">
          <img src="{img_laboratory}" alt="Laboratory 360" class="browser-img" />
        </div>
      </div>

      <div class="slide-info">
        <div class="info-top">
          <div class="tag-pill">IMMERSIVE LAB EXPERIENCE</div>
          <h2 class="slide-main-title">สัมผัสบรรยากาศวิจัยแบบ 360 องศา</h2>
          <p class="slide-desc">
            เปิดประสบการณ์เยี่ยมชมห้องปฏิบัติการวิจัยชั้นนำของคณะวิศวกรรมศาสตร์ มช. ผ่านมุมมองภาพพาโนรามาเสมือนจริง
          </p>

          <ul class="features-list">
            <li class="feature-item">
              <div class="feature-icon">🥽</div>
              <div class="feature-text"><strong>360° Interactive Panoramic:</strong> หมุนดูบรรยากาศห้องวิจัยจริงได้แบบ 360 องศา</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">🔬</div>
              <div class="feature-text"><strong>High-Tech Equipment:</strong> แสดงรายละเอียดเครื่องมือทดสอบ อุปกรณ์การวัด และซอฟต์แวร์วิเคราะห์</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">📍</div>
              <div class="feature-text"><strong>Multi-Department Labs:</strong> รวบรวมแล็บวิจัยครอบคลุมทุกภาควิชา ทั้งแล็บโครงสร้าง, พลังงาน, หุ่นยนต์ และ AI</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">🌐</div>
              <div class="feature-text"><strong>Anywhere Anytime:</strong> ช่วยให้นักศึกษาต่างจังหวัดและต่างชาติสำรวจแล็บได้ล่วงหน้า</div>
            </li>
          </ul>
        </div>

        <div class="metric-card">
          <div>
            <div class="metric-val">Virtual Tour 360°</div>
            <div class="metric-label">นวัตกรรมการนำเสนอห้องแล็บทันสมัย</div>
          </div>
          <div style="font-size: 20pt;">🧪</div>
        </div>
      </div>
    </div>

    <div class="slide-footer">
      <div class="footer-left">
        <span>คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่</span>
        <span class="footer-dot"></span>
        <span>Route: /laboratory</span>
      </div>
      <div>Page 7 of 10</div>
    </div>
  </div>

  <!-- ==================== SLIDE 8: AI CHATBOT (POLAR AI) ==================== -->
  <div class="slide">
    <div class="slide-header">
      <div class="header-brand">
        <img src="{img_logo}" alt="Logo" class="header-logo" />
        <div>
          <div class="header-title-text">ระบบ AI ผู้ช่วย "น้องพอลล่า AI" (Polar AI Chatbot)</div>
          <div class="header-subtitle-text">ผู้ช่วยอัจฉริยะตอบคำถามหลักสูตร ทุน และการรับสมัคร 24 ชม.</div>
        </div>
      </div>
      <div class="header-page-badge">หน้า 07 / 07</div>
    </div>

    <div class="slide-body">
      <div class="browser-frame">
        <div class="browser-topbar">
          <div class="browser-dots">
            <div class="browser-dot dot-red"></div>
            <div class="browser-dot dot-yellow"></div>
            <div class="browser-dot dot-green"></div>
          </div>
          <div class="browser-url">https://grad.eng.cmu.ac.th/?openChatbot=true</div>
        </div>
        <div class="browser-content">
          <img src="{img_chatbot}" alt="Polar AI Chatbot" class="browser-img" />
        </div>
      </div>

      <div class="slide-info">
        <div class="info-top">
          <div class="tag-pill">AI RAG & SCMC CHATGEN API</div>
          <h2 class="slide-main-title">น้องพอลล่า (Polar): ผู้ช่วย AI บัณฑิตศึกษา</h2>
          <p class="slide-desc">
            เชื่อมต่อกับฐานข้อมูลหลักสูตรและ CMU Chatgen API (SCMC) เพื่อตอบคำถามเชิงลึกแก่นักศึกษาตลอด 24 ชั่วโมง
          </p>

          <ul class="features-list">
            <li class="feature-item">
              <div class="feature-icon">🤖</div>
              <div class="feature-text"><strong>Model "polar":</strong> โมเดล AI ภาษาไทยที่เชี่ยวชาญบริบทวิชาการของ มช.</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">📚</div>
              <div class="feature-text"><strong>RAG Knowledge Collection:</strong> ดึงความรู้จากเอกสารหลักสูตร 23 สาขาอย่างแม่นยำ ไม่หลอน (No Hallucination)</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">⚡</div>
              <div class="feature-text"><strong>Floating Interactive UI:</strong> ปุ่มลอยตัวทรงแคปซูล พร้อมหน้าต่างแชตโมเดิร์นที่ใช้งานง่ายบนมือถือ</div>
            </li>
            <li class="feature-item">
              <div class="feature-icon">🔒</div>
              <div class="feature-text"><strong>Secure Proxy Architecture:</strong> ซ่อน API Key ไว้ที่ฝั่ง Express Server ปลอดภัยตามมาตรฐานสากล</div>
            </li>
          </ul>
        </div>

        <div class="metric-card">
          <div>
            <div class="metric-val">Collection RAG</div>
            <div class="metric-label">edfe8788-728d-4da8-a865-2dd758638660</div>
          </div>
          <img src="{img_polar}" alt="Polar" style="width:36px; height:36px; border-radius:50%; object-fit:cover;" />
        </div>
      </div>
    </div>

    <div class="slide-footer">
      <div class="footer-left">
        <span>คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่</span>
        <span class="footer-dot"></span>
        <span>CMU Chatgen API (Open WebUI)</span>
      </div>
      <div>Page 8 of 10</div>
    </div>
  </div>

  <!-- ==================== SLIDE 9: SYSTEM ARCHITECTURE & TECH STACK ==================== -->
  <div class="slide">
    <div class="slide-header">
      <div class="header-brand">
        <img src="{img_logo}" alt="Logo" class="header-logo" />
        <div>
          <div class="header-title-text">สถาปัตยกรรมระบบ & เทคโนโลยี (Architecture & Tech Stack)</div>
          <div class="header-subtitle-text">ความมั่นคงปลอดภัย มาตรฐานข้อมูล และโครงสร้างระบบ</div>
        </div>
      </div>
      <div class="header-page-badge">ภาพรวมระบบ</div>
    </div>

    <div class="slide-body" style="grid-template-columns: 1fr;">
      <div style="display:flex; flex-direction:column; justify-content:space-between; height:100%;">
        <div>
          <div class="tag-pill">MODERN ENTERPRISE STACK</div>
          <h2 class="slide-main-title" style="margin-top:4px;">โครงสร้างสถาปัตยกรรมระบบระดับองค์กร (System Architecture)</h2>
          <p class="slide-desc">
            พัฒนาระบบโดยยึดหลัก Clean Architecture, High Scalability, ความปลอดภัยของข้อมูลตามกฎหมาย PDPA และการเชื่อมโยงระบบนิเวศของมหาวิทยาลัย
          </p>

          <div class="arch-grid">
            <div class="arch-card">
              <div class="arch-icon">🎨</div>
              <div class="arch-title">Frontend Layer</div>
              <div class="arch-desc">
                • EJS (Embedded JavaScript) Templating Engine<br/>
                • Tailwind CSS Utility-First CDN Styling<br/>
                • Vanilla JS Component Widget (Zero bloated dependencies)<br/>
                • Dual-language i18n JSON Architecture
              </div>
            </div>

            <div class="arch-card">
              <div class="arch-icon">⚙️</div>
              <div class="arch-title">Backend & Proxy</div>
              <div class="arch-desc">
                • Node.js & Express.js Framework<br/>
                • Secure API Proxy Gateway ป้องกันการรั่วไหลของ Secret<br/>
                • Session & Browser Cache-busting Optimization<br/>
                • Comprehensive RESTful JSON Endpoints
              </div>
            </div>

            <div class="arch-card">
              <div class="arch-icon">🧠</div>
              <div class="arch-title">AI & Data Ecosystem</div>
              <div class="arch-desc">
                • CMU SCMC Chatgen API Integration<br/>
                • Retrieval-Augmented Generation (RAG) Collection<br/>
                • 2,044 Thesis Metadata Indexed in High-Speed In-Memory DB<br/>
                • 360° Panorama Virtual Laboratory Engine
              </div>
            </div>

            <div class="arch-card">
              <div class="arch-icon">🛡️</div>
              <div class="arch-title">PDPA & Access Control</div>
              <div class="arch-desc">
                • RBAC (Role-Based Access Control) ตามมาตรฐาน<br/>
                • Data Retention Policy ลบ/จัดเก็บตามกรอบเวลาปลอดภัย<br/>
                • ไม่เก็บประวัติข้อมูลส่วนบุคคลอ่อนไหว (Zero Sensitive Logs)<br/>
                • TLS 1.3 / HTTPS Encryption Enforced
              </div>
            </div>

            <div class="arch-card">
              <div class="arch-icon">⚡</div>
              <div class="arch-title">Performance & UX</div>
              <div class="arch-desc">
                • Fast First-Contentful Paint (FCP < 1.0s)<br/>
                • Client-Side Instant Filtering (Zero Page Re-render)<br/>
                • SVG & Optimized JPG Compression<br/>
                • Smooth CSS Transitions & Accessible Touch Targets
              </div>
            </div>

            <div class="arch-card">
              <div class="arch-icon">🎓</div>
              <div class="arch-title">Integration Hub</div>
              <div class="arch-desc">
                • CMU GPAS Online Admissions System<br/>
                • CMU Main Graduate School Portal<br/>
                • Chiang Mai University Central Library (e-Theses)<br/>
                • Faculty of Engineering Research Laboratories
              </div>
            </div>
          </div>
        </div>

        <div class="metric-card" style="margin-top:12px;">
          <div style="display:flex; gap:30px; align-items:center;">
            <div>
              <div class="metric-val">100% Ready for Production</div>
              <div class="metric-label">ผ่านการทดสอบ Live API, Responsive UI และฟังก์ชันหลักครบถ้วน</div>
            </div>
          </div>
          <div style="font-weight:700; color:#4338ca; font-size:10pt;">CMU Engineering Excellence</div>
        </div>
      </div>
    </div>

    <div class="slide-footer">
      <div class="footer-left">
        <span>คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่</span>
        <span class="footer-dot"></span>
        <span>Technology Stack & Architecture</span>
      </div>
      <div>Page 9 of 10</div>
    </div>
  </div>

  <!-- ==================== SLIDE 10: CONCLUSION & SUMMARY ==================== -->
  <div class="slide slide-cover">
    <div class="cover-card" style="max-width: 230mm;">
      <div class="cover-logos">
        <img src="{img_logo}" alt="CMU Logo" class="cover-cmu-logo" />
        <img src="{img_polar}" alt="Polar AI" class="cover-polar-logo" />
      </div>
      <div class="cover-badge">SUMMARY & BUSINESS IMPACT</div>
      <h1 class="cover-title" style="font-size:22pt;">สรุปผลลัพธ์และความสำเร็จของโครงการ</h1>
      <p class="cover-subtitle" style="font-size:11pt; margin-bottom:6mm;">
        ยกระดับการให้บริการข้อมูลและการสื่อสารการศึกษาระดับบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มช. สู่ยุคดิจิทัลเต็มรูปแบบ
      </p>

      <div class="cover-grid" style="grid-template-columns: repeat(3, 1fr); gap:14px;">
        <div class="cover-stat-box" style="text-align:left; padding:12px;">
          <div style="font-size:16pt; margin-bottom:4px;">🚀 1. ประสิทธิภาพ</div>
          <div style="font-size:8.5pt; color:#e0e7ff; line-height:1.45;">
            ช่วยให้ผู้สนใจสมัครสามารถค้นหาหลักสูตร แผนการเรียน และคำนวณค่าธรรมเนียมได้เองในไม่กี่วินาที
          </div>
        </div>
        <div class="cover-stat-box" style="text-align:left; padding:12px;">
          <div style="font-size:16pt; margin-bottom:4px;">🤖 2. นวัตกรรม AI</div>
          <div style="font-size:8.5pt; color:#e0e7ff; line-height:1.45;">
            "น้องพอลล่า AI" ให้คำปรึกษาตลอด 24 ชม. ลดภาระงานตอบคำถามซ้ำซ้อนของเจ้าหน้าที่ประจำภาควิชา
          </div>
        </div>
        <div class="cover-stat-box" style="text-align:left; padding:12px;">
          <div style="font-size:16pt; margin-bottom:4px;">🌐 3. ภาพลักษณ์สากล</div>
          <div style="font-size:8.5pt; color:#e0e7ff; line-height:1.45;">
            ระบบ 2 ภาษา พร้อม 360° Virtual Lab นำเสนอศักยภาพความพร้อมด้านงานวิจัยในระดับนานาชาติ
          </div>
        </div>
      </div>

      <div style="margin-top:8mm; padding-top:6mm; border-top:1px solid rgba(255,255,255,0.15);">
        <p style="font-size:11pt; color:#ffffff; font-weight:700;">
          ขอขอบคุณ คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่
        </p>
        <p style="font-size:8.5pt; color:#c7d2fe; margin-top:3px;">
          https://grad.eng.cmu.ac.th | grad@eng.cmu.ac.th
        </p>
      </div>
    </div>
  </div>

</body>
</html>"""

    html_path = os.path.join(assets_dir, "presentation.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Presentation HTML generated at: {html_path} ({len(html_content)} bytes)")

    # Execute Chrome headless to print to PDF
    pdf_path = os.path.join(base_dir, "CMU_Engineering_Graduate_Presentation.pdf")
    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        f"file:///{html_path.replace(os.sep, '/')}"
    ]
    print(f"Generating PDF with Chrome headless...")
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    if os.path.exists(pdf_path):
        size = os.path.getsize(pdf_path)
        print(f"SUCCESS: Generated PDF at: {pdf_path} ({size:,} bytes)")
    else:
        print(f"FAILED: PDF not found. Stderr: {res.stderr.decode('utf-8', errors='ignore')}")

if __name__ == "__main__":
    main()
