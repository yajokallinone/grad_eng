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

  

  return res.json({ success: true, message: reply });
});

module.exports = router;
