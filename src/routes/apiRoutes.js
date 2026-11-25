const express = require('express');

const router = express.Router();

// Route: Chatbot API (POST /api/chatbot/send-message)
router.post('/chatbot/send-message', async (req, res) => {
  const userMessage = String((req.body && req.body.message) || '').trim().slice(0, 1000);
  const lang = (req.body && req.body.lang === 'en') ? 'en' : 'th';

  if (!userMessage) {
    return res.status(400).json({
      success: false,
      message: lang === 'en' ? 'Empty message' : 'ข้อความว่างเปล่า',
    });
  }

  let reply = null;
  const apiKey = process.env.CHATGEN_API_KEY;
  const apiUrl = process.env.CHATGEN_API_URL || 'https://chatgen.scmc.cmu.ac.th/api/chat/completions';
  const modelName = process.env.CHATGEN_MODEL || 'polar';
  const collectionId = process.env.CHATGEN_COLLECTION_ID || 'edfe8788-728d-4da8-a865-2dd758638660';

  // Attempt to call CMU Chatgen API (Open WebUI)
  if (apiKey) {
    try {
      console.log(`[Chatbot] Sending query to CMU Chatgen API (model: ${modelName}, collection: ${collectionId}, lang: ${lang})...`);
      const systemPrompt = lang === 'en'
        ? 'You are Polar, the AI Graduate Studies Assistant at the Faculty of Engineering, Chiang Mai University. Please respond in English concisely and helpfully.'
        : 'คุณคือน้องพอลล่า (Polar) AI ผู้ช่วยบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่ กรุณาตอบเป็นภาษาไทยอย่างสุภาพ กระชับ และเป็นประโยชน์';

      const response = await fetch(apiUrl, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${apiKey}`,
        },
        body: JSON.stringify({
          model: modelName,
          messages: [
            { role: 'system', content: systemPrompt },
            { role: 'user', content: userMessage },
          ],
          files: [
            { type: 'collection', id: collectionId },
          ],
        }),
      });

      if (response.ok) {
        const data = await response.json();
        reply = data?.choices?.[0]?.message?.content || null;
        console.log('[Chatbot] Successfully received response from Chatgen API.');
      } else {
        const errorText = await response.text();
        console.warn(`[Chatbot] Chatgen API responded with HTTP ${response.status}:`, errorText.slice(0, 200));
      }
    } catch (err) {
      console.error('[Chatbot] Chatgen API connection error:', err.message);
    }
  } else {
    console.log('[Chatbot] CHATGEN_API_KEY not found in environment, using keyword fallback.');
  }

  // Intelligent Fallback Rules (when API key is unset, network fails, or model is silent)
  if (!reply) {
    const msg = userMessage.toLowerCase();

    if (lang === 'en') {
      // English Fallbacks
      if (/admission|apply|application|register|schedule|deadline|requirement|gpas|qualif/.test(msg)) {
        reply = 'For Graduate Admissions (Master\'s & Ph.D.) at the Faculty of Engineering, Chiang Mai University:\n\n• Check admission schedules, requirements, and submit your online application at **CMU Registration Office (GPAS)**: [https://admission.reg.cmu.ac.th/gpas/](https://admission.reg.cmu.ac.th/gpas/)\n• You can also explore all 23 programs and specific qualifications at [/programs](/programs).';
      } else if (/scholarship|funding|grant|tuition|fee|cmugs|ta|ra|assistantship/.test(msg)) {
        reply = 'The Faculty of Engineering and Chiang Mai University provide prestigious scholarships for graduate students:\n\n1. **CMU Graduate Scholarship (CMUGS 2026)** for applicants with outstanding academic records\n2. **Teaching & Research Assistantships (TA/RA 2026)**\n\nDownload official announcements and guidelines at [/scholarships](/scholarships).';
      } else if (/program|curriculum|major|degree|master|phd|doctorate|course|study time|weekend|evening/.test(msg)) {
        reply = 'The Faculty of Engineering offers **23 Graduate Programs** (Master\'s & Ph.D.) across engineering fields:\n\n• Civil, Electrical, Mechanical, Industrial, Environmental, Mining\n• Computer, Data Science, Energy, and Plasma/MEMS Engineering\n\nBoth regular weekday and flexible weekend/evening schedules are offered. View details, credits, and tuition fees at [/programs](/programs).';
      } else if (/research|thesis|theses|publication|keyword|paper|ai|ev|semiconductor|wireless|energy/.test(msg)) {
        reply = 'Our repository includes **over 2,044 graduate theses and publications** featuring a cascading directory and two-level keyword filtering (AI, EV, Semiconductor, Wireless, Renewable Energy, etc.). Explore theses at [/research](/research).';
      } else if (/lab|laboratory|virtual|360|tour|equipment/.test(msg)) {
        reply = 'Take an immersive **360° Virtual Laboratory Tour** of our state-of-the-art engineering research laboratories across 4 departments (WebGL 360° Panorama) at [/laboratory](/laboratory).';
      } else {
        reply = 'Hello! I am Polar, your AI Graduate Studies Assistant at the Faculty of Engineering, Chiang Mai University.\n\nHow can I help you today? You can ask about:\n• Admissions & Applications ([https://admission.reg.cmu.ac.th/gpas/](https://admission.reg.cmu.ac.th/gpas/))\n• 23 Graduate Programs & Tuition ([/programs](/programs))\n• Scholarships (CMUGS & TA/RA) ([/scholarships](/scholarships))\n• Research & 2,044 Thesis Publications ([/research](/research))\n• 360° Virtual Lab Tours ([/laboratory](/laboratory))';
      }
    } else {
      // Thai Fallbacks
      if (/สมัคร|เข้าศึกษา|รับสมัคร|สมัครเรียน|admission|apply|gpas|วันรับสมัคร|กำหนดการ|คุณสมบัติ/.test(msg)) {
        reply = 'สำหรับการเข้าศึกษาต่อระดับบัณฑิตศึกษา (ป.โท - ป.เอก) คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่:\n\n• สามารถตรวจสอบคุณสมบัติผู้สมัคร กำหนดการ และยื่นใบสมัครออนไลน์ได้ที่ **ระบบรับสมัครสำนักทะเบียน มช. (GPAS)** ที่ [https://admission.reg.cmu.ac.th/gpas/](https://admission.reg.cmu.ac.th/gpas/)\n• หรือศึกษาข้อมูลหลักสูตรทั้ง 23 สาขาได้ที่เมนู [/programs](/programs) ครับ';
      } else if (/ทุน|scholarship|ค่าเทอม|ค่าธรรมเนียม|ta|ra|cmugs|ผู้ช่วย/.test(msg)) {
        reply = 'คณะวิศวกรรมศาสตร์และมหาวิทยาลัยเชียงใหม่มีทุนการศึกษาหลากหลายประเภทเพื่อสนับสนุนนักศึกษาบัณฑิตศึกษา ได้แก่:\n\n1. **ทุน CMU Graduate Scholarship (CMUGS 2569)** สำหรับผู้มีผลการเรียนดีเด่น\n2. **ทุนผู้ช่วยสอนและผู้ช่วยวิจัย (TA/RA 2569)**\n\nสามารถตรวจสอบคุณสมบัติและดาวน์โหลดประกาศทุนฉบับเต็มได้ที่เมนู [/scholarships](/scholarships) ครับ';
      } else if (/หลักสูตร|สาขา|program|major|ป\.โท|ป\.เอก|master|phd|เรียนเสาร์|ภาคพิเศษ|เปิดสอน/.test(msg)) {
        reply = 'คณะวิศวกรรมศาสตร์ มช. เปิดสอนระดับบัณฑิตศึกษาทั้งหมด **23 หลักสูตร** (ครอบคลุมทั้ง ป.โท และ ป.เอก) ในสาขาวิชาหลัก ได้แก่:\n\n• วิศวกรรมโยธา, ไฟฟ้า, เครื่องกล, อุตสาหการ, สิ่งแวดล้อม, เหมืองแร่\n• วิศวกรรมคอมพิวเตอร์, วิทยาการข้อมูล, วิศวกรรมพลังงาน และพลาสมา/MEMS\n\nมีทั้งแผนการเรียนปกติ (จันทร์-ศุกร์) และแผนพิเศษ (เสาร์-อาทิตย์ / นอกเวลาราชการ) ดูรายละเอียดหน่วยกิตและค่าธรรมเนียมได้ที่หน้า [/programs](/programs) ครับ';
      } else if (/วิจัย|วิทยานิพนธ์|thesis|research|ai|ev|หุ่นยนต์|keyword|คีย์เวิร์ด|อิเล็กทรอนิกส์/.test(msg)) {
        reply = 'ระบบมี **คลังวิทยานิพนธ์และผลงานวิจัยบัณฑิตศึกษากว่า 2,044 เรื่อง** พร้อมระบบสืบค้นแบบ Cascading Accordion แยกตามภาควิชาและคีย์เวิร์ดสำคัญ (เช่น AI, EV, Semiconductor, Wireless, Renewable Energy) สามารถค้นหาผลงานและอ่านบทคัดย่อได้ที่เมนู [/research](/research) ครับ';
      } else if (/lab|แล็บ|ห้องปฏิบัติการ|360|ทัวร์|virtual/.test(msg)) {
        reply = 'คุณสามารถเยี่ยมชม **ห้องปฏิบัติการวิจัยจริง (Virtual Lab 360°)** ของคณะวิศวกรรมศาสตร์ มช. ผ่านเทคโนโลยีพาโนรามาเสมือนจริง 360 องศา พร้อมข้อมูลเครื่องมือวิจัยขั้นสูงได้ที่หน้า [/laboratory](/laboratory) ครับ';
      } else {
        reply = 'สวัสดีครับ! ยินดีต้อนรับสู่ระบบสารสนเทศบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่\n\nท่านสามารถสอบถามข้อมูลเกี่ยวกับ:\n• การรับสมัครเข้าศึกษาต่อ ป.โท - ป.เอก ([https://admission.reg.cmu.ac.th/gpas/](https://admission.reg.cmu.ac.th/gpas/))\n• โครงสร้างหลักสูตร 23 สาขา ([/programs](/programs))\n• ทุนการศึกษา CMUGS และ TA/RA ([/scholarships](/scholarships))\n• คลังวิทยานิพนธ์ 2,044 รายการ ([/research](/research))\n• เยี่ยมชมห้องแล็บเสมือนจริง 360° ([/laboratory](/laboratory)) ได้เลยครับ';
      }
    }
  }

  return res.json({ success: true, message: reply });
});

module.exports = router;
