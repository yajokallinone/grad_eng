const express = require('express');

const router = express.Router();

// Route: Chatbot API (POST /api/chatbot/send-message)
router.post('/chatbot/send-message', async (req, res) => {
  const userMessage = String((req.body && req.body.message) || '').trim().slice(0, 1000);
  if (!userMessage) {
    return res.status(400).json({ success: false, message: 'Empty message' });
  }

  let reply = null;
  const apiKey = process.env.CHATGEN_API_KEY;

  if (apiKey) {
    try {
      const response = await fetch('https://chatgen.scmc.cmu.ac.th/api/chat/completions', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${apiKey}`,
        },
        body: JSON.stringify({
          model: 'polar',
          messages: [{ role: 'user', content: userMessage }],
          files: [
            { type: 'collection', id: 'edfe8788-728d-4da8-a865-2dd758638660' },
            { type: 'collection', id: 'd37b4f2d-6614-4110-9cff-9b7b8afe9d78' },
          ],
        }),
      });
      if (response.ok) {
        const data = await response.json();
        reply = data?.choices?.[0]?.message?.content || null;
      }
    } catch (err) {
      console.error('Chatgen API Error:', err.message);
    }
  }

  if (!reply) {
    const patterns = [
      { reg: /สวัสดี|hello|hi/i, ans: 'สวัสดี! 👋 ยินดีที่ได้พบคุณ มีอะไรให้ช่วยไหม?' },
      { reg: /ขอบคุณ|thanks/i, ans: 'ยินดีค่ะที่ได้ช่วยเหลือ! 😊' },
      { reg: /ราคา|ค่าเทอม|ค่าธรรมเนียม|cost|price|fee/i, ans: 'สำหรับข้อมูลค่าธรรมเนียมการศึกษา สามารถดูได้ในหน้ารายละเอียดของแต่ละหลักสูตรเลยค่ะ' },
      { reg: /โปรแกรม|หลักสูตร|สาขา|program|course/i, ans: 'คณะวิศวกรรมศาสตร์เปิดสอน 23 หลักสูตร ครอบคลุม 10 สาขาวิชา สามารถดูได้ที่เมนู "หลักสูตร" ค่ะ' },
      { reg: /ทุน|scholarship|tara/i, ans: 'สามารถดาวน์โหลดประกาศทุนบัณฑิตศึกษา มช. (CMUGS 2569) และทุน TA/RA ได้ที่เมนู "ทุน" ค่ะ' },
      { reg: /ติดต่อ|contact|help/i, ans: 'ติดต่อสอบถามเพิ่มเติมได้ที่ งานบริการการศึกษา คณะวิศวกรรมศาสตร์ โทร. 053-944179 ต่อ 116 ค่ะ' },
    ];
    const matched = patterns.find((p) => p.reg.test(userMessage));
    reply = matched
      ? matched.ans
      : 'ขอโทษค่ะ เข้าใจไม่ได้นะ 🤔 คุณสามารถถามเกี่ยวกับหลักสูตร ทุนการศึกษา งานวิจัย หรือติดต่อทีมสนับสนุนโดยตรงได้ที่ 053-944179 ต่อ 116 ค่ะ';
  }

  return res.json({ success: true, message: reply });
});

module.exports = router;
