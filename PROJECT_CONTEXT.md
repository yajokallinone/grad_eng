# PROJECT_CONTEXT.md — CMU Engineering Graduate Studies Website

เอกสารสรุปโครงสร้าง สถาปัตยกรรม และบริบทของโปรเจกต์เว็บไซต์การเข้าศึกษาต่อระดับบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่ (`cmu-eng-graduate-node`) สำหรับให้ AI Agent หรือนักพัฒนาคนถัดไปอ่านทำความเข้าใจและทำงานต่อได้ทันทีโดยไม่ต้องวิเคราะห์โค้ดใหม่ทั้งหมด

---

## 1. Tech Stack & Runtime

- **Runtime:** Node.js (`>= 18.0.0`)
- **Backend Framework:** Express.js (`^5.3.0`)
- **Template Engine:** EJS (`^7.0.2`) — Server-Side Rendering (SSR)
- **Frontend Styling & UI:**
  - Tailwind CSS (โหลดผ่าน CDN ใน `views/partials/head.ejs`)
  - Bootstrap Icons (`1.11.3` ผ่าน CDN)
  - Google Fonts (`Plus Jakarta Sans`, `Noto Sans Thai`, `Sarabun`)
  - Vanilla JavaScript สำหรับ Interactive UI (Carousel, Client-side Filtering, Modal, Pagination)
- **Data Storage:** Static JSON files (ไม่มีการเชื่อมต่อฐานข้อมูลภายนอก ข้อมูลทั้งหมดถูกโหลดเข้า Memory หรือดึงผ่าน Static JSON)
- **Deployment Target:** Vercel (`@vercel/node` Serverless Function + Edge Static CDN)

---

## 2. โครงสร้างไฟล์และโฟลเดอร์ (Directory Structure)

```text
graduate-node/
├── server.js                      # Entry point ของ Express app, ตั้งค่า View Engine, Middleware, Routes และ Export app สำหรับ Vercel
├── vercel.json                    # ตั้งค่าการ Build และ Routing บน Vercel (Static filesystem ก่อน แล้วส่งเข้า server.js)
├── package.json                   # Dependencies: express, ejs, cookie-parser, dotenv
├── src/
│   ├── config/
│   │   └── datasets.js            # โหลดไฟล์ JSON หลักเข้าหน่วยความจำ (programs, i18n, laboratories, categories, theses) และเก็บ mapping รูปปก majorCovers
│   ├── middleware/
│   │   └── i18n.js                # Middleware จัดการภาษา (TH/EN) จาก ?lang= หรือ Cookie 'locale' และผูกตัวแปรลง res.locals
│   ├── routes/
│   │   ├── pageRoutes.js          # Routes สำหรับหน้าเว็บหลัก (/, /programs, /programs/:code, /research, /scholarships, /laboratory)
│   │   └── apiRoutes.js           # Routes สำหรับ API (POST /api/chatbot/send-message)
│   └── data/
│       ├── programs.json          # ข้อมูลหลักสูตรบัณฑิตศึกษาทั้ง 23 หลักสูตร (แผนการเรียน, หน่วยกิต, วันเรียน, ค่าเทอม, คุณสมบัติ)
│       ├── laboratories.json      # ข้อมูลห้องปฏิบัติการ 360° ของ 4 ภาควิชา (Civil, Electrical, Environmental, Plasma) พร้อมตั้งค่าขอบเขตการหมุน (minPitch, maxPitch, minYaw, maxYaw, initPitch, initYaw) แยกตามแต่ละห้อง
│       └── i18n.json              # คำแปล UI สองภาษา (th, en)
├── public/
│   ├── data/
│   │   ├── categories.json        # หมวดหมู่คำสำคัญ 2 ระดับ (Main Category & Subcategory) ของวิทยานิพนธ์
│   │   ├── theses.json            # ข้อมูลวิทยานิพนธ์ทั้งหมด 2,044 รายการ (มีฟิลด์ major และ major_en ครบ 100% ทุกรายการ)
│   │   ├── teachers.json          # ข้อมูลรหัสอาจารย์และสาขาวิชา
│   │   └── majors.json            # ข้อมูลรายชื่อสาขาวิชาอ้างอิง
│   ├── docs/scholarships/         # ไฟล์ PDF ประกาศทุนการศึกษา (CMUGS_2569_th.pdf, Announcement_2026_en.pdf, 69_tara_th.pdf, 69_tara_en.pdf)
│   ├── images/
│   │   ├── labs/                  # ไฟล์รูปภาพ 360° Equirectangular พาโนรามาของห้องปฏิบัติการ (civil-1-360.jpg, civil-2-360.jpg, ee_1.jpg, ee_2.jpg, env_1.jpg, env_2.jpg, pls_1.jpg)
│   │   └── programs/              # รูปภาพแบนเนอร์, โลโก้คณะ (logo.png), โลโก้ภาควิชา และรูปปกหลักสูตร
│   └── js/
│       └── chatbot.js             # สคริปต์ Floating AI Chatbot Widget (ปัจจุบันถูกคอมเมนต์ซ่อนไว้ใน footer.ejs)
└── views/
    ├── partials/
    │   ├── head.ejs               # <head>, Tailwind Config (ธีมสีม่วง มช. #6861ac), Global CSS, และ include('navbar')
    │   ├── navbar.ejs             # แถบเมนูลอยทรงแคปซูล (Floating Capsule Navbar), โลโก้คณะ, ปุ่มสลับภาษา TH/EN
    │   └── footer.ejs             # ส่วนท้ายเว็บ, Scroll Reveal Observer script
    ├── home.ejs                   # หน้าแรก (Clean & Modern Hero, กล่องสถิติภาพรวม 4 มิติ, การ์ด 4 เส้นทางหลักรวม Virtual Lab 360°, รายชื่อภาควิชาแบบ Compact Grid, และเอกสารดาวน์โหลดทุนการศึกษา)
    ├── programs.ejs               # หน้ารวมหลักสูตร + ตัวกรอง Tactile Filter Pills (ระดับ, เวลาเรียน, ค่าเทอม, ภาควิชา)
    ├── program-show.ejs           # หน้ารายละเอียดหลักสูตร + แท็บสลับแผนการเรียน (Plan Tab Switcher)
    ├── research.ejs               # หน้าค้นหางานวิจัย/วิทยานิพนธ์ (กรอง Keyword 2 ระดับ, Toolbar ค้นหาและเรียงลำดับ)
    ├── scholarships.ejs           # หน้าดาวน์โหลดเอกสารประกาศทุนการศึกษา (2-Column Document Bento Cards)
    └── laboratory.ejs             # หน้าห้องปฏิบัติการ 360 องศา (Three.js WebGL Viewer + GSAP ScrollTrigger + Lenis) ไม่มีภาพนิ่งกวนสายตา รองรับหลายห้องต่อภาควิชา และจำกัดองศาการหมุนเฉพาะแต่ละรูป
```

---

## 3. รายละเอียดฟีเจอร์และการทำงานสำคัญ

### 3.1 ระบบสองภาษา (i18n Middleware)
- ไฟล์: `src/middleware/i18n.js`
- อ่านค่าภาษาจาก Query Parameter `?lang=th|en` หรือ Cookie `locale` (ค่าเริ่มต้นคือ `'th'`)
- หากส่ง `?lang=th` หรือ `?lang=en` มา จะบันทึก Cookie `locale` อายุ 1 ปี
- ผูกตัวแปรเข้ากับ `res.locals` เพื่อให้ทุกไฟล์ `.ejs` เรียกใช้ได้ทันที:
  - `locale`: `'th'` หรือ `'en'`
  - `th`: `boolean` (`true` เมื่อเป็นภาษาไทย)
  - `currentPath`: path ปัจจุบัน (ใช้สร้างลิงก์สลับภาษาใน `navbar.ejs`)
  - `t(key)`: ฟังก์ชันแปลข้อความจาก `src/data/i18n.json` (ตัด prefix `site.` อัตโนมัติ)
  - `translateField(item, key)`: ดึงฟิลด์ภาษาอังกฤษ (`${key}_en`) เมื่อ `locale === 'en'` และแปลง Array เป็น `<ul><li>...</li></ul>`

### 3.2 หน้าหลักสูตรและการกรองระดับแผนการเรียน (`/programs`)
- ไฟล์: `src/routes/pageRoutes.js` และ `views/programs.ejs`
- ข้อมูลใน `src/data/programs.json` มี 23 หลักสูตร โดยแต่ละหลักสูตรมีอาร์เรย์ `plans` (บางหลักสูตรมีทั้งแผนปกติ `จันทร์–ศุกร์` และแผนพิเศษ `เสาร์–อาทิตย์` หรือ `ภาคค่ำ` ซึ่งมีค่าเทอมต่างกัน)
- ใน `src/routes/pageRoutes.js`:
  - ฟังก์ชัน `classifyStudyTime(dateStudy)` จำแนกเวลาเรียนของแต่ละแผนเป็น `'weekday'` (จันทร์–ศุกร์), `'weekend'` (เสาร์–อาทิตย์), หรือ `'evening'` (ภาคค่ำ จ./พ./ศ. เย็น และ อาทิตย์)
  - ฟังก์ชัน `classifyFeeBucket(feeField)` สกัดตัวเลขค่าเทอมต่อภาคการศึกษา (`ภาคการศึกษาละ X บาท`) และจำแนกเป็น 3 ช่วง:
    - `'le_30000'`: ไม่เกิน 30,000 บาท/เทอม
    - `'30001_40000'`: 30,001 – 40,000 บาท/เทอม
    - `'gt_40000'`: มากกว่า 40,000 บาท/เทอม
  - ส่งข้อมูล `programMeta[code]` ที่มีรายการ `plans` และ `defaultSummary` ไปฝังใน attribute `data-plans` และ `data-default-summary` ของการ์ดแต่ละหลักสูตร
- ใน `views/programs.ejs`:
  - รองรับการกรองร่วมกันทั้ง **คำค้นหา**, **ระดับปริญญา**, **เวลาเรียน/วันเรียน**, **ค่าเทอมต่อภาคการศึกษา**, และ **ภาควิชา**
  - เมื่อผู้ใช้เลือกกรองเวลาเรียนหรือค่าเทอม การ์ดหลักสูตรจะอัปเดตข้อมูลตัวอย่างบนการ์ด (หน่วยกิต, วันเรียน, ระยะเวลา, ค่าเทอม) ให้ตรงกับแผนการเรียนที่ตรงเงื่อนไขโดยอัตโนมัติ
  - ปุ่ม Radio ทุกตัวสามารถคลิกซ้ำเพื่อยกเลิกการเลือกได้ และปุ่ม `#btn-reset-filters` ล้างค่าทั้งหมดได้ทันทีโดยไม่ต้องรีโหลดหน้า

### 3.3 หน้างานวิจัยและวิทยานิพนธ์ (`/research`)
- ไฟล์: `views/research.ejs`, `public/data/categories.json`, และ `public/data/theses.json`
- **โครงสร้างการแสดงผลแบบ Cascading (Cascading Accordion List Architecture):**
  - แสดงผลรายชื่อ **หลักสูตร/ภาควิชาครบทั้ง 12 สาขาวิชาในรูปแบบ Cascading Accordion** เรียงต่อกันลงมาอย่างเป็นระเบียบ ไม่ใช้ Card ขนาดใหญ่ ช่วยประหยัดพื้นที่หน้าจอสูงสุด
  - แต่ละแถบหลักสูตรมี ไอคอนภาควิชา, ชื่อสาขาวิชา (TH/EN), ชื่อภาควิชา, แท็กตัวอย่าง, Badge แสดงจำนวนหัวข้องานวิจัย (คำนวณแบบ Dynamic ตาม Keyword และคำค้นหา), ปุ่มลัด "ข้อมูลหลักสูตร" (`/programs/:code`), และปุ่มลูกศรคลี่ดูหัวข้อ
  - เมื่อคลิกที่แถบหลักสูตรใด แถวนั้นจะ **Cascade คลี่รายการหัวข้องานวิจัยของหลักสูตรนั้นลงมาทันที** พร้อมการค้นหา การเรียงลำดับ การแบ่งหน้าย่อยในตัว และคลิกเปิด Modal ดูรายละเอียดได้โดยไม่ต้องเปลี่ยนหน้า
  - **ซ่อนสาขาที่ไม่มีผลงานวิจัยอัตโนมัติ:** เมื่อพิมพ์ค้นหาหรือเลือกคำสำคัญ หากสาขาใดไม่มีผลงานวิจัยที่ตรงเงื่อนไข (`count === 0`) ระบบจะไม่แสดงแถบของสาขานั้นเลย เพื่อความกระชับและไม่รกหน้าจอ (จะแสดงเฉพาะสาขาที่มีผลงานจริงเท่านั้น)
  - มีปุ่ม "ย่อทั้งหมด (Collapse All)" สำหรับพับเก็บทุกแถบได้อย่างรวดเร็ว
  - ซ่อน Hero Banner ด้านบนโดยอัตโนมัติเมื่อมีการค้นหาหรือเลือกตัวกรอง เพื่อคืนพื้นที่หน้าจอให้กับเนื้อหาผลลัพธ์
- **การปรับปรุงคำสำคัญหมวดไฟฟ้า (Electrical & Electronics):**
  - **Level 1:** เพิ่ม/ปรับเป็น `Electronics` และ `Electrical`
  - **Level 2:** รองรับ 7 หมวดหมู่ย่อยครบถ้วน ได้แก่ `EV`, `Electronics`, `Electrical`, `Semiconductor`, `Telecommunication`, `Optical`, และ `Wireless`
  - มีการจัดทำ Pattern Matching และแท็ก Keyword เพิ่มเติมใน `public/data/theses.json` อย่างแม่นยำ
- **การแสดงผลสาขาวิชา (ไม่แสดงชื่ออาจารย์):**
  - ทั้งในการ์ดรายการวิทยานิพนธ์ (`#thesis-list`) และใน Modal รายละเอียด (`#thesisModal`) จะ **ไม่แสดงชื่ออาจารย์ที่ปรึกษา** แต่แสดงเฉพาะ **สาขาวิชา (`major` / `major_en`)**
  - ข้อมูลใน `public/data/theses.json` ทั้ง 2,044 รายการ มีฟิลด์ `major` และ `major_en` ครบ 100%
- **ลิงก์เชื่อมโยงสาขาวิชาไปยังหน้าหลักสูตร (`getProgramUrl`):**
  - ป้ายชื่อสาขาวิชาในหน้างานวิจัยและใน Modal เป็นลิงก์ `<a href="/programs/:code">` ที่คลิกเพื่อเปิดหน้ารายละเอียดของหลักสูตรนั้นได้ทันที

### 3.4 โทนสีและอัตลักษณ์ (Theme & Branding)
- **สีหลัก (Primary Color):** `#6861ac` (สีม่วงดอกรักประจำมหาวิทยาลัยเชียงใหม่)
- กำหนดค่าผ่าน `tailwind.config.theme.extend.colors` ใน `views/partials/head.ejs` โดยปรับพาเลตต์สี `brand`, `indigo`, `violet`, `pink`, และ `fuchsia` ให้เป็นเฉดสีม่วง มช. (`#6861ac` ที่ระดับ `600`) เพื่อให้คลาสสีทั้งหมดของเว็บไซต์คุมโทนเดียวกัน
- **โลโก้เว็บไซต์:** ใช้ไฟล์ `public/images/logo.png` (โลโก้ช้างชูเฟือง ENGINEERING CHIANG MAI UNIVERSITY) แสดงผลที่ Navbar (`views/partials/navbar.ejs`) และ Favicon (`views/partials/head.ejs`)

### 3.5 ระบบ AI Chatbot (สถานะปัจจุบัน: เปิดใช้งานแล้ว)
- Backend API อยู่ที่ `POST /api/chatbot/send-message` (`src/routes/apiRoutes.js`) รองรับการเชื่อมต่อกับ Chatgen API (`process.env.CHATGEN_API_KEY`) พร้อมระบบ Smart Rule-based Fallback ตอบคำถามข้อมูลหลักสูตร การสมัคร ทุน และวิทยานิพนธ์ได้ทันที
- Frontend Widget อยู่ที่ `public/js/chatbot.js` แสดงผล Floating Widget ปุ่มทรงกลมสีม่วง มช. ที่มุมขวาล่าง พร้อม Quick Chips คำถามยอดนิยม
- **สถานะปัจจุบัน:** เปิดใช้งานแล้วใน `views/partials/footer.ejs` (`<script src="/js/chatbot.js"></script>`)

---

## 4. การรันในเครื่องและการ Deploy บน Vercel

### การรันในเครื่อง (Local Development)
```bash
npm install
npm run dev     # รันด้วย node --watch server.js ที่พอร์ต 3000
# หรือ
npm start       # รันด้วย node server.js
```

### การตั้งค่า Vercel (`vercel.json` & `server.js`)
- ใน `server.js`:
  - รัน `app.listen(PORT)` เฉพาะเมื่อ `require.main === module`
  - ส่งออก `module.exports = app;` เพื่อให้ `@vercel/node` นำ Express app ไปรันเป็น Serverless Function
- ใน `vercel.json`:
  - กำหนด `includeFiles`: `["views/**", "src/**", "public/**"]` เพื่อให้ไฟล์ EJS templates และ JSON datasets ถูกรวมเข้า Serverless bundle
  - กำหนด `routes`: ให้เช็ค `{ "handle": "filesystem" }` ก่อน (เพื่อให้ไฟล์ Static ใน `public/` ถูกเสิร์ฟผ่าน Vercel CDN โดยตรง) แล้วจึงส่ง Request ที่เหลือไปที่ `"dest": "server.js"`
- เมื่อแก้ไขโค้ดและ `git push` ขึ้น GitHub ระบบของ Vercel จะดึงโค้ดไปติดตั้ง Dependencies และ Deploy อัตโนมัติโดยไม่ต้องตั้งค่าเพิ่มบน Dashboard (ยกเว้นกรณีเปิดใช้ Chatbot ให้ตั้งค่า `CHATGEN_API_KEY` ใน Environment Variables ของ Vercel)
