# DATAFLOW_AND_POLICIES.md
## แผนผังการไหลของข้อมูล (Data Flow Diagram) และนโยบายการควบคุมการเข้าถึง / การเก็บรักษาข้อมูล
### ระบบเว็บไซต์การศึกษาต่อระดับบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่ (`cmu-eng-graduate-node`)

---

## 1. บทนำและขอบเขต (Introduction & Scope)

เอกสารฉบับนี้จัดทำขึ้นเพื่อระบุและกำหนดมาตรฐานสถาปัตยกรรมการไหลของข้อมูล (Data Flow Diagram: DFD), นโยบายการควบคุมการเข้าถึงข้อมูล (Access Control Policy), และนโยบายการจัดเก็บและทำลายข้อมูล (Data Retention Policy) สำหรับระบบเว็บไซต์การศึกษาต่อระดับบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่

### 1.1 วัตถุประสงค์
1. เพื่อให้ทีมผู้พัฒนาและผู้ดูแลระบบเห็นภาพเส้นทางการไหลของข้อมูล (Data Pipelines) ทั้งหมด
2. เพื่อกำหนดกรอบความมั่นคงปลอดภัยไซเบอร์ (Cybersecurity) และการควบคุมสิทธิ์การเข้าถึงข้อมูล
3. เพื่อสร้างแนวปฏิบัติในการจัดเก็บข้อมูล (Data Lifecycle) ให้สอดคล้องกับ พ.ร.บ. คุ้มครองข้อมูลส่วนบุคคล พ.ศ. 2562 (PDPA) และมาตรฐานสารสนเทศของมหาวิทยาลัยเชียงใหม่

---

## 2. แผนผังการไหลของข้อมูล (Data Flow Diagram: DFD)

### 2.1 แผนภาพบริบทระดับ 0 (DFD Level 0 — Context Diagram)

แสดงปฏิสัมพันธ์ระหว่างเอนทิตีภายนอก (External Entities) กับระบบเว็บไซต์บัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มช.

```mermaid
flowchart TD
    User["ผู้ใช้งานทั่วไป / ผู้สนใจศึกษาต่อ (Public User)"]
    Admin["ผู้ดูแลระบบ / เจ้าหน้าที่คณะ (Admin / Staff)"]
    CMU_REG["ระบบรับสมัครมหาวิทยาลัยเชียงใหม่ (CMU Reg GPAS)"]
    Chatgen["ระบบปัญญาประดิษฐ์ (CMU Chatgen API)"]
    Vercel_CDN["เครือข่ายส่งมอบเนื้อหา (Vercel Edge CDN)"]

    System(["ระบบเว็บไซต์บัณฑิตศึกษา วิศวะ มช. (Express.js SSR + Static Edge)"])

    User -->|"1. ร้องขอหน้าเว็บ / ค้นหางานวิจัย / เลือกภาษา"| System
    System -->|"2. ส่งมอบหน้าเว็บ EJS (SSR) + สื่อ 360°"| User
    User -->|"3. กดปุ่ม 'การเข้าศึกษาต่อ'"| CMU_REG
    System -->|"4. ส่งข้อความสอบถาม (POST /api/chatbot)"| Chatgen
    Chatgen -->|"5. ผลลัพธ์คำตอบจากโมเดล Polar"| System
    Admin -->|"6. อัปเดตข้อมูล JSON / Git Commit & Push"| System
    System -->|"7. ปรับใช้โค้ดและไฟล์ข้อมูลอัตโนมัติ"| Vercel_CDN
```

---

### 2.2 แผนภาพกระบวนการระดับ 1 (DFD Level 1 — System Processes)

จำแนกกระบวนการทำงานหลักภายในระบบออกเป็น 5 กระบวนการสำคัญ:

```mermaid
flowchart TB
    subgraph Users ["ผู้ใช้งาน (Users)"]
        ClientBrowser["Web Browser (Desktop / Mobile)"]
    end

    subgraph Server_Boundary ["ขอบเขตระบบ Express.js Backend"]
        P1["1.0 จัดการภาษาและบริบทเว็บ<br>(i18n Middleware)"]
        P2["2.0 ให้บริการหน้าเว็บหลัก<br>(Page Controller SSR)"]
        P3["3.0 ให้บริการไฟล์ข้อมูลและสื่อ<br>(Static Asset Server)"]
        P4["4.0 บริการประมวลผลแชตบอต<br>(Chatbot Proxy API)"]
    end

    subgraph Data_Stores ["คลังข้อมูล (Data Stores)"]
        DS_Programs[("D1: ข้อมูลหลักสูตร<br>(programs.json)")]
        DS_Theses[("D2: คลังวิทยานิพนธ์<br>(theses.json)")]
        DS_Categories[("D3: หมวดหมู่งานวิจัย<br>(categories.json)")]
        DS_Labs[("D4: ข้อมูลห้องแล็บ 360°<br>(laboratories.json)")]
        DS_i18n[("D5: คำแปลสองภาษา<br>(i18n.json)")]
        DS_Media[("D6: เอกสาร PDF / รูปภาพ 360°<br>(/public/docs, /images)")]
        CookieStore[("D7: เบราว์เซอร์คุกกี้<br>(locale cookie)")]
    end

    subgraph External_Services ["บริการภายนอก (External Services)"]
        Ext_GPAS["CMU Reg GPAS Admission"]
        Ext_Chatgen["CMU Chatgen Polar API"]
    end

    ClientBrowser -->|"HTTP Request + ?lang= / Cookie"| P1
    P1 <-->|"บันทึก / อ่านค่าภาษา"| CookieStore
    P1 <-->|"ดึงพจนานุกรมคำแปล"| DS_i18n
    P1 -->|"ส่งต่อ Request + res.locals"| P2

    P2 <-->|"อ่านข้อมูลหลักสูตร"| DS_Programs
    P2 <-->|"อ่านข้อมูลห้องปฏิบัติการ"| DS_Labs
    P2 -->|"เรนเดอร์หน้าแรก / หลักสูตร / ทุน / แล็บ 360°"| ClientBrowser

    ClientBrowser -->|"Fetch API: /data/theses.json, /data/categories.json"| P3
    P3 <-->|"ดึงข้อมูลวิทยานิพนธ์ 2,044 รายการ"| DS_Theses
    P3 <-->|"ดึงข้อมูลหมวดหมู่ 2 ระดับ"| DS_Categories
    P3 <-->|"ส่งมอบภาพ 360° / เอกสารทุน PDF"| DS_Media
    P3 -->|"ส่ง JSON Dataset & Static Files"| ClientBrowser

    ClientBrowser -->|"ประมวลผล Cascading Filter & Search ภายในเบราว์เซอร์"| ClientBrowser

    ClientBrowser -->|"POST /api/chatbot/send-message"| P4
    P4 -->|"Bearer Auth + JSON Body"| Ext_Chatgen
    Ext_Chatgen -->|"คำตอบคำถาม"| P4
    P4 -->|"JSON Response"| ClientBrowser

    ClientBrowser -->|"คลิก 'การเข้าศึกษาต่อ' (External Link)"| Ext_GPAS
```

---

### 2.3 รายละเอียดกระบวนการและการไหลของข้อมูล (Process Specifications)

#### กระบวนการที่ 1: การโหลดหน้าเว็บและการจัดการภาษา (i18n Flow)
1. เมื่อผู้ใช้เข้าสู่ระบบ เบราว์เซอร์จะส่ง HTTP Request พร้อม Query Parameter `?lang=th|en` หรือส่งผ่าน Cookie `locale`
2. `src/middleware/i18n.js` ตรวจสอบความถูกต้อง หากมี Query String จะเขียน Cookie `locale` บันทึกไว้ 1 ปี (`maxAge: 31536000000`, `httpOnly: true`, `sameSite: 'lax'`)
3. ผูกฟังก์ชันตัวช่วย `t()` และ `translateField()` ลงใน `res.locals` เพื่อให้ EJS ทุกไฟล์เรนเดอร์เนื้อหาเป็นภาษาที่ถูกต้อง

#### กระบวนการที่ 2: การค้นหาและสืบค้นงานวิจัยแบบ Cascading (Client-side Data Flow)
1. ในหน้า `/research` เบราว์เซอร์จะดึงไฟล์ `theses.json` (2,044 รายการ) และ `categories.json` ผ่าน HTTP GET แบบอะซิงโครนัส
2. การประมวลผล Keyword Level 1 (`Electronics`, `Electrical`, `AI`, ฯลฯ) และ Level 2 (`EV`, `Semiconductor`, `Telecommunication`, ฯลฯ) ดำเนินการบนหน่วยความจำของ Client 100%
3. ผลลัพธ์แสดงเป็นแถบหลักสูตรแบบ **Cascading Accordion List**:
   - สาขาที่ไม่มีผลงานวิจัย (`count === 0`) จะถูกกรองออกอัตโนมัติ
   - เมื่อคลิกที่แถบหลักสูตร แถวนั้นจะคลี่แสดงรายการวิทยานิพนธ์ย่อยทันทีโดยไม่ต้องโหลดหน้าใหม่

#### กระบวนการที่ 3: การเยี่ยมชมห้องปฏิบัติการ 360 องศา (Three.js WebGL Flow)
1. หน้า `/laboratory` โหลดรายการห้องแล็บและขอบเขตมุมมองจาก `laboratories.json`
2. ผู้ใช้เลือกห้องแล็บ -> Three.js TextureLoader โหลดภาพ Equirectangular จาก `/images/labs/` เข้าสู่ GPU Memory
3. มีการจำกัด Pitch และ Yaw ภายใน Client-side script เพื่อให้การหมุนชมสมจริง

---

## 3. นโยบายการควบคุมการเข้าถึง (Access Control Policy)

### 3.1 การจัดหมวดหมู่ข้อมูล (Data Classification)

| ระดับความลับ (Level) | ประเภทข้อมูล (Data Type) | ตัวอย่างข้อมูล | สิทธิ์การเข้าถึง (Access Authorization) |
|---|---|---|---|
| **Public (สาธารณะ)** | ข้อมูลทั่วไปของหลักสูตร | รหัสหลักสูตร, แผนการเรียน, หน่วยกิต, วันเรียน, ค่าเทอม | บุคคลทั่วไปเข้าถึงได้โดยไม่ต้องระบุตัวตน |
| **Public (สาธารณะ)** | ผลงานวิทยานิพนธ์และงานวิจัย | ชื่อวิทยานิพนธ์ (ไทย/อังกฤษ), สาขาวิชา, คำสำคัญ | บุคคลทั่วไปเข้าถึงได้ (ไม่แสดงชื่ออาจารย์ที่ปรึกษา) |
| **Public (สาธารณะ)** | ประกาศทุนการศึกษา | ไฟล์ PDF ประกาศทุน CMUGS และ TA/RA | บุคคลทั่วไปดาวน์โหลดได้ |
| **Public (สาธารณะ)** | สื่อภาพพาโนรามา 360° | ภาพห้องแล็บ Equirectangular | บุคคลทั่วไปเข้าชมได้ |
| **Confidential (ความลับ)** | กุญแจและโทเค็นระบบ (Secrets) | `CHATGEN_API_KEY`, API Credentials | เฉพาะ Runtime Environment บนเซิร์ฟเวอร์เท่านั้น |
| **Restricted (ห้ามเผยแพร่)** | รหัสอาจารย์ที่ปรึกษา (Advisors Code) | รหัสรหัสอาจารย์ `FBxx` ใน `teachers.json` | ซ่อนจากการแสดงผลในหน้าเว็บ (แสดงเฉพาะสาขาวิชา) |

---

### 3.2 สิทธิ์การเข้าถึงตามบทบาท (Role-Based Access Control: RBAC)

```mermaid
flowchart LR
    subgraph Roles ["บทบาทผู้ใช้งาน (RBAC)"]
        R_Guest["ผู้เยี่ยมชมทั่วไป (Guest)"]
        R_Dev["นักพัฒนา (Developer)"]
        R_Admin["ผู้ดูแลระดับสูง (Admin / CI/CD)"]
    end

    subgraph Permissions ["สิทธิ์การกระทำ (Permissions)"]
        P_Read["อ่านข้อมูลหน้าเว็บ / ดาวน์โหลด PDF / สืบค้นงานวิจัย"]
        P_Code["แก้ไขโค้ด / ปรับปรุง JSON ใน Local Repository"]
        P_Deploy["Deploy ขึ้น Production บน Vercel / จัดการ Environment Secrets"]
    end

    R_Guest --> P_Read
    R_Dev --> P_Read
    R_Dev --> P_Code
    R_Admin --> P_Read
    R_Admin --> P_Code
    R_Admin --> P_Deploy
```

1. **ผู้เยี่ยมชมทั่วไป (Guest / Public User):**
   - มีสิทธิ์อ่าน (Read-Only) ข้อมูลสาธารณะทั้งหมด
   - ไม่มีสิทธิ์แก้ไข เขียน หรือลบข้อมูลใดๆ บนเซิร์ฟเวอร์
   - ไม่สามารถเข้าถึงตัวแปร Environment Variables หรือ API Keys ได้
2. **นักพัฒนา (Developer):**
   - มีสิทธิ์อ่านและแก้ไขไฟล์โค้ด (Source Code) และไฟล์ข้อมูล JSON ใน Repository
   - ต้องผ่านการยืนยันตัวตนด้วย SSH Key หรือ 2FA บน GitHub ก่อน Push การเปลี่ยนแปลง
3. **ผู้ดูแลระบบ / ผู้ถือครองบัญชี Deploy (Vercel Admin):**
   - มีสิทธิ์กำหนดค่า Environment Variables (`CHATGEN_API_KEY`)
   - มีสิทธิ์บริหารจัดการ Domain, DNS, และ Rollback เวอร์ชันของระบบ

---

### 3.3 มาตรการความปลอดภัยทางเทคนิค (Technical Security Controls)

1. **การรักษาความปลอดภัยของคุกกี้ (Cookie Hardening):**
   - คุกกี้ `locale` ถูกกำหนดคุณสมบัติ:
     - `httpOnly: true`: ป้องกันการเข้าถึงคุกกี้ผ่าน JavaScript บนเบราว์เซอร์ เพื่อลดความเสี่ยงจาก Cross-Site Scripting (XSS)
     - `sameSite: 'lax'`: ป้องกันการโจมตีแบบ Cross-Site Request Forgery (CSRF)
     - `path: '/'`
2. **การป้องกัน Denial of Service (DoS / Resource Exhaustion):**
   - จำกัดขนาดของ JSON Request Payload ที่ `express.json({ limit: '1mb' })`
   - ใน API Endpoint `/api/chatbot/send-message` จำกัดความยาวของข้อความผู้ใช้ไม่เกิน 1,000 ตัวอักษร (`slice(0, 1000)`)
3. **การจัดการข้อผิดพลาดและข้อมูลระบบ (Error Handling & Information Disclosure):**
   - มี Fallback 404 Handler และ 500 Central Error Handler
   - ไม่แสดง Stack Trace ที่ละเอียดเกี่ยวกับระบบปฏิบัติการหรือพาธไฟล์ภายในแก่ผู้ใช้งานทั่วไป
4. **ความปลอดภัยของสิทธิ์การเรียก API ภายนอก (Backend Proxying):**
   - Client ไม่มีการเรียกใช้ `CHATGEN_API_KEY` โดยตรง
   - เบราว์เซอร์ส่งข้อความมาที่ Backend ของระบบ (`POST /api/chatbot/send-message`) แล้วระบบจะทำหน้าที่เป็น Proxy เชื่อมต่อกับ Chatgen API เพื่อรักษาความปลอดภัยของ API Key ไม่ให้รั่วไหลออกสู่สาธารณะ

---

## 4. นโยบายการเก็บรักษาและทำลายข้อมูล (Data Retention Policy)

### 4.1 ตารางกำหนดระยะเวลาการเก็บรักษาข้อมูล (Data Retention Schedule)

| ประเภทข้อมูล (Data Category) | แหล่งจัดเก็บ (Storage Medium) | ระยะเวลาจัดเก็บ (Retention Period) | ผู้รับผิดชอบ (Custodian) | วิธีการทำลาย/กำจัดข้อมูล (Disposal Method) |
|---|---|---|---|---|
| **ข้อมูลหลักสูตร (Programs)** | `src/data/programs.json` | ตลอดอายุการใช้งานหลักสูตร (ทบทวนทุกภาคการศึกษา) | งานบริการการศึกษา คณะวิศวะ มช. | ปรับปรุงข้อมูลทับไฟล์เดิมผ่าน Git Commit |
| **ข้อมูลวิทยานิพนธ์ (Theses)** | `public/data/theses.json` | ถาวร (ข้อมูลประวัติทางวิชาการ) | งานวิจัยและวิเทศสัมพันธ์ | ไม่ทำลาย แต่เก็บเป็นบันทึกทางประวัติศาสตร์ |
| **ประกาศทุนการศึกษา (PDFs)** | `public/docs/scholarships/` | 1 ปีการศึกษา หรือจนกว่าจะมีประกาศฉบับใหม่ | งานบริหารงานวิจัย / บัณฑิตศึกษา | ลบไฟล์เอกสารเก่าออกจากเซิร์ฟเวอร์ และนำไฟล์ใหม่เข้าแทนที่ |
| **ภาพแล็บ 360° (Equirectangular)** | `public/images/labs/` | ตลอดระยะเวลาที่ห้องปฏิบัติการยังเปิดให้บริการ | ภาควิชาเจ้าของห้องปฏิบัติการ | ลบไฟล์ภาพเมื่อห้องปฏิบัติการยุติการดำเนินงานหรือปรับปรุงสถานที่ |
| **คุกกี้ภาษา (Locale Cookie)** | Client Browser Storage | 1 ปีนับจากวันที่ผู้ใช้เลือกภาษาล่าสุด | Client Browser (ผู้ใช้ล้างได้เอง) | หมดอายุอัตโนมัติ (Browser Auto-purge) |
| **Serverless Execution Logs** | Vercel Platform Dashboard | 30 วัน (มาตรฐาน Vercel Logging) | Vercel Platform | หมุนเวียนลบอัตโนมัติ (Automated Rotation) |

---

### 4.2 วงจรชีวิตและการจัดการข้อมูล (Data Lifecycle Management)

```mermaid
flowchart LR
    Create["1. สร้าง/รับข้อมูล<br>(Creation / Ingestion)"]
    Store["2. จัดเก็บข้อมูล<br>(JSON Datasets / Static Storage)"]
    Use["3. นำไปใช้งาน<br>(SSR Views / Client Search)"]
    Review["4. ตรวจสอบประจำปี<br>(Annual Review)"]
    Archive["5. จัดเก็บประวัติ/ปรับปรุง<br>(Update / Git Versioning)"]
    Dispose["6. ลบทิ้งเมื่อหมดอายุ<br>(Secure Deletion)"]

    Create --> Store --> Use --> Review
    Review -->|"หลักสูตร/ทุนมีการเปลี่ยนแปลง"| Archive
    Review -->|"เอกสารหมดอายุ/ยกเลิก"| Dispose
```

1. **การรับข้อมูลและนำเข้า (Ingestion):**
   - ข้อมูลหลักสูตร ทุน และวิทยานิพนธ์ ต้องได้รับการตรวจสอบความถูกต้องจากเจ้าหน้าที่งานบริการการศึกษา หรือภาควิชาที่เกี่ยวข้องก่อนนำเข้าสู่ระบบ
2. **การสำรองข้อมูล (Backup & Disaster Recovery):**
   - โค้ดและชุดข้อมูล JSON ทั้งหมดถูกจัดเก็บในระบบควบคุมเวอร์ชัน (Git Version Control)
   - มีสำเนาข้อมูลทั้งใน Local Repository ของนักพัฒนา และ Remote Repository บน GitHub
   - เมื่อเกิดเหตุฉุกเฉินหรือข้อมูลเสียหาย สามารถย้อนกลับ (Rollback) ไปยัง Commit ก่อนหน้าได้ทันทีภายในระยะเวลาไม่เกิน 5 นาที (RTO < 5 mins, RPO = 0)
3. **การทำลายข้อมูลอย่างปลอดภัย (Secure Disposal):**
   - ไฟล์เอกสารประกาศทุนหรือภาพถ่ายที่ไม่ใช้งานแล้ว จะถูกลบออกจากไดเรกทอรีโครงการและ Commit การเปลี่ยนแปลงขึ้น GitHub
   - ข้อมูลแคชบน Vercel Edge CDN จะถูก Purge อัตโนมัติเมื่อมีการ Deploy รอบใหม่

---

## 5. การปฏิบัติตามกฎหมายและความเป็นส่วนตัว (Privacy & Compliance)

1. **การคุ้มครองข้อมูลส่วนบุคคล (PDPA Compliance):**
   - เว็บไซต์นี้เป็นศูนย์รวมข้อมูลสาธารณะ ไม่มีการเก็บรวบรวมข้อมูลส่วนบุคคลที่สามารถระบุตัวตนผู้เข้าชมได้ (Personally Identifiable Information: PII) เช่น ชื่อ, นามสกุล, เบอร์โทรศัพท์, หรือเลขบัตรประชาชน
   - ไม่มีการจัดเก็บชื่ออาจารย์ที่ปรึกษาวิทยานิพนธ์บนหน้าแสดงผลสาธารณะ โดยแสดงเฉพาะสาขาวิชาที่เกี่ยวข้อง
   - การสมัครเข้าศึกษาต่อจริงจะเกิดขึ้นบนระบบสารสนเทศของสำนักทะเบียนและประมวลผล มหาวิทยาลัยเชียงใหม่ (CMU Reg GPAS) ซึ่งมีนโยบาย PDPA กำกับดูแลโดยตรง
2. **คุกกี้ที่จำเป็นอย่างยิ่ง (Strictly Necessary Cookies):**
   - คุกกี้ `locale` ที่จัดเก็บ ทำหน้าที่เพียงจดจำภาษาที่ผู้ใช้เลือก (TH หรือ EN) เพื่อประโยชน์ในการแสดงผลของหน้าเว็บเท่านั้น ไม่มีการใช้ Tracking Cookie หรือ Advertising Cookie ใดๆ ทั้งสิ้น

---

## 6. ช่องทางการติดต่อและการทบทวนนโยบาย (Policy Review & Contacts)

* **ความถี่ในการทบทวนนโยบาย:** กำหนดให้มีการทบทวนแผนผังข้อมูลและนโยบายความมั่นคงปลอดภัยสารสนเทศอย่างน้อยปีละ 1 ครั้ง หรือทุกครั้งที่มีการปรับปรุงสถาปัตยกรรมระบบครั้งใหญ่
* **หน่วยงานผู้รับผิดชอบ:**
  * งานบริการการศึกษาและพัฒนาคุณภาพนักศึกษา คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่
  * เบอร์โทรศัพท์: 053-944179
  * เว็บไซต์ทางการ: [https://eng.cmu.ac.th](https://eng.cmu.ac.th)
