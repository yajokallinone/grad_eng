| คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่<br>แผนภาพการไหลของข้อมูลและสถาปัตยกรรมระบบ<br>Data Flow Diagram / System Architecture Diagram | รหัสเอกสาร ENG-PDPA-F02<br>เวอร์ชัน 1.0<br>ฉบับสมบูรณ์ |
|---|---|
| **วิธีกรอกแบบฟอร์ม** | กรอกข้อมูลของระบบของท่านในช่องว่าง • ช่อง ☐ ให้ทำเครื่องหมาย ☒ ในข้อที่เลือก • หากไม่มีข้อมูลให้ใส่ “-” (ไม่เว้นว่าง) |

---

### ส่วนที่ 1 ข้อมูลทั่วไปของระบบ

| หัวข้อ | รายละเอียด |
|---|---|
| **ชื่อระบบ** | ระบบเว็บไซต์การศึกษาต่อระดับบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่ (`cmu-eng-graduate-node`) |
| **เวอร์ชันระบบ / วันที่จัดทำแผนภาพ** | เวอร์ชัน 1.0.0 / วันที่ 24 พฤศจิกายน 2569 |
| **ผู้จัดทำแผนภาพ** | ทีมพัฒนาระบบสารสนเทศบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มช. |
| **ที่ตั้งเซิร์ฟเวอร์** | Vercel Edge Network (Global Edge Serverless Infrastructure) เชื่อมโยง CDN ภาคพื้นเอเชียตะวันออกเฉียงใต้ (สิงคโปร์ / ฮ่องกง) |
| **ข้อมูลอ่อนไหวที่ไหลในระบบ** | - *(ไม่มีการประมวลผลข้อมูลส่วนบุคคลอ่อนไหว (Sensitive Data) หรือข้อมูลบัตรประชาชน ข้อมูลทั้งหมดเป็นข้อมูลหลักสูตรและวิชาการสาธารณะ)* |

---

### ส่วนที่ 2 การยืนยันตัวตนผู้ใช้ผ่าน CMU Account

| หัวข้อ | รายละเอียด |
|---|---|
| **วิธียืนยันตัวตนผู้ใช้** | ☐ CMU Account (OAuth 2.0 Authorization Code)<br>☐ CMU Account (SAML)<br>☐ บัญชีภายในระบบ<br>☒ อื่น ๆ : **ไม่ต้องยืนยันตัวตน (Anonymous Public Access)** สำหรับผู้เยี่ยมชมทั่วไปเพื่อความสะดวกรวดเร็วในการเข้าถึงข้อมูลการศึกษา |
| **ผู้ให้บริการยืนยันตัวตน (IdP)** | - *(ระบบเปิดสาธารณะ ไม่มีการจัดเก็บข้อมูลส่วนบุคคลของผู้ใช้)* |
| **Client ID / Redirect URI** | - *(การยืนยันตัวตนจริงจะเกิดขึ้นเมื่อผู้ใช้คลิกลิงก์ 'การเข้าศึกษาต่อ' ไปยังระบบสำนักทะเบียน มช. https://admission.reg.cmu.ac.th/gpas/)* |
| **ข้อมูลที่ขอจาก CMU Account (scope)** | - |
| **การยืนยันตัวตนหลายปัจจัย (MFA)** | ☒ บังคับสำหรับผู้ดูแลระบบ *(ผ่าน GitHub 2FA และ Vercel 2FA ในการ Deploy Source Code)*<br>☐ บังคับสำหรับผู้ใช้ทั่วไป<br>☐ ไม่ใช้ |
| **การจัดการ token / session** | ใช้ **Locale Cookie** (`locale=th|en`) อายุ 1 ปี กำหนดค่า `httpOnly: true`, `sameSite: 'lax'`, และ `path: '/'` เพื่อจดจำภาษาที่เลือกใช้งานเท่านั้น |
| **การกำหนดสิทธิ์หลังยืนยันตัวตน** | ผู้ใช้ภายนอกได้รับสิทธิ์อ่านข้อมูลสาธารณะ (Public Read-Only) อัตโนมัติ |
| **ผู้ใช้ที่ไม่มี CMU Account** | สามารถเข้าชมข้อมูลหลักสูตร งานวิจัย ทุนการศึกษา และทัวร์ห้องแล็บ 360° ได้ตามปกติโดยไม่มีข้อจำกัด |

#### ตารางขั้นตอนการร้องขอข้อมูลและการส่งต่อไปยังระบบรับสมัคร

| ขั้นที่ | ผู้กระทำ | รายละเอียดขั้นตอน | ข้อมูลที่ส่ง |
|---|---|---|---|
| **1** | ผู้ใช้ทั่วไป | เข้าสู่หน้าเว็บไซต์หลักผ่านเบราว์เซอร์ | HTTP GET Request + `Cookie: locale` (ถ้ามี) |
| **2** | ระบบ (Express.js) | ตรวจสอบภาษาและประมวลผลเรนเดอร์หน้าเว็บ (SSR) | HTML Page + Header คุกกี้ภาษา |
| **3** | ผู้ใช้ทั่วไป | ค้นหาข้อมูลวิทยานิพนธ์ หรือคลิกดูตัวอย่างห้องปฏิบัติการ 360° | คำค้นหา (Search Query), รหัสคีย์เวิร์ด (Level 1/2) |
| **4** | ระบบ (Client/Edge) | ส่งมอบชุดข้อมูล JSON และภาพ 360° เพื่อประมวลผลในเบราว์เซอร์ | `theses.json`, `categories.json`, ภาพ 360° |
| **5** | ผู้ใช้ทั่วไป | ส่งคำถามผ่าน AI Chatbot Widget (ถ้าใช้งาน) | ข้อความสอบถาม (User Message String) |
| **6** | ระบบ (Backend Proxy) | ส่งต่อไปยัง CMU Chatgen API และส่งคำตอบกลับสู่ผู้ใช้ | Payload ข้อความ + คำตอบจาก AI |
| **7** | ผู้ใช้ทั่วไป | คลิกปุ่ม **"การเข้าศึกษาต่อ"** เพื่อสมัครเรียน | Redirection URL ไปยัง `https://admission.reg.cmu.ac.th/gpas/` |

---

### ส่วนที่ 3 แผนภาพการไหลของข้อมูล (DFD Level 1)

แผนภาพแสดงเอนทิตีภายนอก กระบวนการ คลังข้อมูล เส้นทางไหลของข้อมูล (F1–F8) และขอบเขตความเชื่อถือ (Trust Boundary):

```mermaid
flowchart TB
    subgraph External_Entities ["ผู้เกี่ยวข้องภายนอก (External Entities)"]
        User["ผู้ใช้งานทั่วไป / นักศึกษา<br>(Public User)"]
        Admin["ผู้ดูแลระบบ / นักพัฒนา<br>(Admin / Developer)"]
        Ext_GPAS["ระบบรับสมัครสำนักทะเบียน มช.<br>(CMU Reg GPAS)"]
        Ext_Chatgen["ระบบ AI มหาวิทยาลัยเชียงใหม่<br>(CMU Chatgen API)"]
    end

    subgraph Trust_Boundary ["ขอบเขตความเชื่อถือของระบบ (Trust Boundary — HTTPS / Serverless)"]
        P1(("1.0<br>จัดการภาษา<br>(i18n Middleware)"))
        P2(("2.0<br>ให้บริการเพจ SSR<br>(Page Controller)"))
        P3(("3.0<br>ส่งมอบข้อมูล Static<br>(Asset & Data Pipeline)"))
        P4(("4.0<br>ส่งต่อคำถาม AI<br>(Chatbot Proxy API)"))

        DS_Programs[("D1: ข้อมูลหลักสูตร<br>programs.json")]
        DS_Theses[("D2: คลังวิทยานิพนธ์<br>theses.json")]
        DS_Categories[("D3: หมวดหมู่งานวิจัย<br>categories.json")]
        DS_Labs[("D4: ข้อมูลห้องปฏิบัติการ<br>laboratories.json")]
        DS_i18n[("D5: คำแปล UI สองภาษา<br>i18n.json")]
        DS_Media[("D6: ประกาศทุน PDF / ภาพ 360°<br>/docs, /images")]
        CookieStore[("D7: เบราว์เซอร์คุกกี้<br>locale (th/en)")]
    end

    User -->|"F1: ร้องขอหน้าเว็บ + ?lang="| P1
    P1 <-->|"F2: อ่าน/เขียนคุกกี้ภาษา + i18n"| CookieStore
    P1 <--> DS_i18n
    P1 --> P2
    P2 <-->|"F3: ดึงข้อมูลหลักสูตร/ห้องแล็บ"| DS_Programs
    P2 <--> DS_Labs
    P2 -->|"F4: ส่งมอบหน้าเว็บ EJS HTML (SSR)"| User

    User -->|"F5: ดึงข้อมูลงานวิจัย / สื่อ 360°"| P3
    P3 <--> DS_Theses
    P3 <--> DS_Categories
    P3 <--> DS_Media
    P3 -->|"F6: ส่งมอบ JSON 2,044 รายการ + สื่อ 360°"| User

    User -->|"F7: สอบถามข้อมูลผ่าน Chatbot"| P4
    P4 <-->|"F8: ส่งคำถาม + รับคำตอบ (Bearer Secret)"| Ext_Chatgen

    User -.->|"ส่งต่อไปยังระบบรับสมัครทางการ (External Link)"| Ext_GPAS
    Admin -.->|"Git Push (SSH/2FA) ปรับปรุงข้อมูล"| Trust_Boundary
```

---

### ส่วนที่ 4 ตารางรายการข้อมูลที่ไหลในระบบ (Data Flow Inventory)

| รหัส | จาก → ถึง | ข้อมูลที่ไหล | ประเภทข้อมูล | โปรโตคอล / การป้องกัน |
|---|---|---|---|---|
| **F1** | ผู้ใช้งาน (User) → กระบวนการ 1.0 (i18n) | คำร้องขอหน้าเว็บ (URL Path), ภาษาที่ต้องการ (`?lang=th\|en`), ค่าคุกกี้ `locale` | ข้อมูลการตั้งค่าระบบ (Configuration Data) | HTTPS / TLS 1.3 |
| **F2** | กระบวนการ 1.0 ↔ คลัง D7 (Cookie) / D5 (i18n) | ค่าภาษาที่บันทึก (`th` หรือ `en`), คำแปล UI ตามพจนานุกรม | ข้อมูลการตั้งค่าระบบ | Memory Read / HTTP Set-Cookie (`httpOnly`, `sameSite: lax`) |
| **F3** | กระบวนการ 2.0 (Page Controller) ↔ คลัง D1, D4 | โครงสร้างหลักสูตร 23 สาขา, แผนการเรียน, ค่าเทอม, องศาหมุนห้องแล็บ 360° | ข้อมูลการศึกษาและสถาปัตยกรรมสาธารณะ | File System Read (JSON In-Memory Cache) |
| **F4** | กระบวนการ 2.0 → ผู้ใช้งาน (User) | โครงสร้างหน้าเว็บ EJS ที่เรนเดอร์สำเร็จ (HTML/CSS/JS) | ข้อมูลสาธารณะ (Public Web Content) | HTTPS / TLS 1.3 (Vercel Edge Delivery) |
| **F5** | ผู้ใช้งาน (User) → กระบวนการ 3.0 (Asset Server) | การเรียกไฟล์ `/data/theses.json`, `/data/categories.json`, ภาพแล็บ 360° | คำร้องขอทรัพยากรคงที่ (Asset Requests) | HTTPS / TLS 1.3 |
| **F6** | กระบวนการ 3.0 → ผู้ใช้งาน (User) | รายการวิทยานิพนธ์ 2,044 เรื่อง (ชื่อเรื่อง, สาขาวิชา, คำสำคัญ), ภาพ Equirectangular, ไฟล์ประกาศทุน PDF | ข้อมูลวิชาการสาธารณะ (ไม่มีข้อมูลอ่อนไหว) | HTTPS / Content-Type: application/json / Cache-Control: max-age=3600 |
| **F7** | ผู้ใช้งาน (User) → กระบวนการ 4.0 (Chatbot Proxy) | ข้อความคำถามของผู้ใช้งาน (จำกัดไม่เกิน 1,000 ตัวอักษร) | ข้อความสนทนาทั่วไป (Non-PII Query) | HTTPS POST / JSON Body Payload |
| **F8** | กระบวนการ 4.0 ↔ บริการภายนอก (CMU Chatgen API) | ข้อความคำถาม + รหัสคอลเลกชัน + คำตอบของโมเดล Polar | ข้อมูลสนทนาและกุญแจระบบ | HTTPS POST / Authorization: Bearer `CHATGEN_API_KEY` (เข้ารหัสบนเซิร์ฟเวอร์) |

---

### ส่วนที่ 5 สถาปัตยกรรมระบบและเครือข่าย (System Architecture)

```mermaid
flowchart TD
    subgraph Zone_User ["โซนผู้ใช้งาน (Internet / Client Zone)"]
        Browser["เบราว์เซอร์ผู้ใช้งาน (Web Browser Client)<br>• Three.js WebGL Engine<br>• Cascading Search Engine"]
    end

    subgraph Zone_Edge ["โซนเครือข่ายขอบและ CDN (Edge / DMZ Zone)"]
        Edge_WAF["Vercel Global Edge Network<br>• Web Application Firewall (WAF)<br>• DDoS Protection & SSL/TLS Termination<br>• Edge Static CDN Cache"]
    end

    subgraph Zone_App ["โซนแอปพลิเคชันไร้เซิร์ฟเวอร์ (Serverless Application Zone)"]
        NodeApp["Node.js Express.js Runtime (Serverless Function)<br>• i18n Middleware<br>• SSR Template Renderer (EJS)<br>• Chatbot Proxy Handler"]
        StaticStorage["JSON Datasets & File Assets<br>• programs.json, laboratories.json, i18n.json<br>• theses.json, categories.json<br>• PDF Docs & 360° Panorama Images"]
    end

    subgraph Zone_External ["โซนบริการภายนอกมหาวิทยาลัยเชียงใหม่ (External Services Zone)"]
        CMU_GPAS["CMU Reg GPAS Admission System<br>(https://admission.reg.cmu.ac.th/gpas/)"]
        CMU_Chatgen["CMU Chatgen AI Platform<br>(https://chatgen.scmc.cmu.ac.th)"]
    end

    subgraph Zone_Management ["โซนบริหารจัดการและควบคุมระบบ (Management Zone)"]
        GitHub["GitHub Enterprise / Repository<br>• Source Code Version Control<br>• Protected Branches + 2FA Enforcement"]
    end

    Browser -->|"HTTPS (Port 443)"| Edge_WAF
    Edge_WAF -->|"เสิร์ฟ Static Assets โดยตรง (Cache Hit)"| Browser
    Edge_WAF -->|"ส่งต่อ Dynamic SSR Requests"| NodeApp
    NodeApp <--> StaticStorage

    Browser -.->|"คลิกสมัครเรียน (Redirection)"| CMU_GPAS
    NodeApp -->|"Secure HTTPS API Call + Bearer Token"| CMU_Chatgen

    GitHub -->|"CI/CD Webhook Deploy"| Edge_WAF
```

---

#### ▌ 5.1 บัญชีรายการส่วนประกอบระบบ

| ส่วนประกอบ | หน้าที่ | ระบบปฏิบัติการ/ซอฟต์แวร์ | ข้อมูลที่เก็บ |
|---|---|---|---|
| **Reverse Proxy + WAF (Edge)** | ป้องกันการโจมตี DDoS, ตรวจสอบความถูกต้องของ Header, จัดการ SSL/TLS Certificate และแคชไฟล์คงที่ | Vercel Edge Network / Cloudflare Infrastructure | แคชไฟล์ HTML, CSS, JavaScript, JSON, รูปภาพ 360° |
| **Node.js App Serverless** | ประมวลผล Server-Side Rendering (SSR) จัดการภาษา i18n และเป็น Proxy ให้ Chatbot API | Node.js (>= 18.0.0), Express.js 5.3.0, EJS Template Engine | ไม่เก็บข้อมูลถาวร (Stateless Serverless Execution) |
| **Static Data Storage** | จัดเก็บชุดข้อมูลหลักสูตร วิทยานิพนธ์ และหมวดหมู่คำสำคัญ | Flat JSON Files (In-Repository / CDN) | ข้อมูล 23 หลักสูตร, วิทยานิพนธ์ 2,044 รายการ, คำแปล UI |
| **Document & Media Storage** | ให้บริการดาวน์โหลดเอกสารประกาศทุนและภาพห้องแล็บ 360° | Vercel Edge Static Storage / Git LFS | ไฟล์ประกาศทุน PDF (4 ฉบับ), ไฟล์ภาพ Equirectangular 360° |
| **Secrets & Config Vault** | จัดเก็บกุญแจเชื่อมต่อบริการ AI ภายนอก | Vercel Environment Variables Console (AES-256 Encrypted) | `CHATGEN_API_KEY`, การตั้งค่าพอร์ตระบบ |
| **Bastion / CI-CD Gateway** | ช่องทางควบคุมการปรับใช้โค้ดและเผยแพร่ระบบ | GitHub Version Control + Vercel Automated CI/CD Pipeline | ประวัติการแก้ไขโค้ด (Git History), Deployment Artifacts |

---

#### ▌ 5.2 โซนความเชื่อถือและช่องทางดูแลระบบ
* **โซนผู้ใช้/อุปกรณ์:** การเชื่อมต่อจากอุปกรณ์ของผู้ใช้ภายนอกผ่านเครือข่ายอินเทอร์เน็ตสาธารณะ ต้องสื่อสารผ่านโพรโทคอลเข้ารหัส HTTPS (TLS 1.3) ที่พอร์ต 443 เท่านั้น
* **โซนเครือข่ายที่เปิดจาก Internet (DMZ):** Vercel Edge Network ทำหน้าที่เป็นด่านหน้าคัดกรองภัยคุกคาม (DDoS Mitigation, WAF) และเสิร์ฟ Static Assets จาก Edge Cache ทั่วโลก
* **โซนแอปพลิเคชัน / โซนข้อมูล:** ทำงานในสภาวะแวดล้อม Serverless Execution ที่ถูกแยกส่วน (Isolated Container Environment) ไม่มี Port หรือ Service ภายในถูกเปิดทิ้งไว้สู่สาธารณะ
* **ช่องทางดูแลระบบและผู้ให้บริการภายนอก:** ผู้ดูแลระบบและนักพัฒนาเข้าถึงระบบผ่าน GitHub Repository ที่เปิดใช้ 2FA และบริหารจัดการคอนฟิกผ่าน Vercel Dashboard ผ่านช่องทางที่มีการยืนยันตัวตนระดับสูงเท่านั้น

---

<br>

| ผู้จัดทำ ...........................................................<br>( ........................................................... )<br>ตำแหน่ง: หัวหน้าทีมพัฒนาระบบสารสนเทศ<br>วันที่ ....... / ....... / .......... | ผู้ตรวจสอบ ...........................................................<br>( ........................................................... )<br>ตำแหน่ง: รองคณบดีฝ่ายเทคโนโลยีสารสนเทศ คณะวิศวะ มช.<br>วันที่ ....... / ....... / .......... |
|---|---|
