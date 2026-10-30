const http = require('http');
const fs = require('fs');
const path = require('path');
const { URL } = require('url');

// Load .env if present (zero-dependency)
const envPath = path.join(__dirname, '.env');
if (fs.existsSync(envPath)) {
  fs.readFileSync(envPath, 'utf8')
    .split(/\r?\n/)
    .forEach((line) => {
      const match = line.match(/^\s*([\w.-]+)\s*=\s*(.*)?\s*$/);
      if (match && !process.env[match[1]]) {
        process.env[match[1]] = (match[2] || '').replace(/^['"]|['"]$/g, '');
      }
    });
}

const PORT = process.env.PORT || 3000;

// Load static JSON datasets
const programs = JSON.parse(fs.readFileSync(path.join(__dirname, 'src/data/programs.json'), 'utf8'));
const i18n = JSON.parse(fs.readFileSync(path.join(__dirname, 'src/data/i18n.json'), 'utf8'));
const categories = JSON.parse(fs.readFileSync(path.join(__dirname, 'public/data/categories.json'), 'utf8'));
const theses = JSON.parse(fs.readFileSync(path.join(__dirname, 'public/data/theses.json'), 'utf8'));

// Major cover image mapping
const majorCovers = {
  construction_engineering_meng: '/images/programs/prog-civil.jpg',
  civil_engineering_meng: '/images/programs/prog-civil.jpg',
  civil_engineering_phd: '/images/programs/prog-civil.jpg',
  data_science_meng: '/images/programs/prog-datascience.jpg',
  data_science_phd: '/images/programs/prog-datascience.jpg',
  geo_resource_engineering_meng: '/images/programs/prog-mining.jpg',
  electrical_engineering_meng: '/images/programs/prog-electrical.jpg',
  electrical_engineering_phd: '/images/programs/prog-electrical.jpg',
  industial_engineering_master: '/images/programs/prog-industrial.jpg',
  industial_engineering_phd: '/images/programs/prog-industrial.jpg',
  logging_engineering_meng: '/images/programs/prog-industrial.jpg',
  industial_management_master: '/images/programs/prog-industrial.jpg',
  me_master: '/images/programs/prog-mechanical.jpg',
  me_phd: '/images/programs/prog-mechanical.jpg',
  advanced_computational_engineering_master: '/images/programs/prog-mechanical.jpg',
  energy_master: '/images/programs/prog-energy.jpg',
  energy_phd: '/images/programs/prog-energy.jpg',
  agricultural_engineering_meng: '/images/programs/prog-energy.jpg',
  computer_engineering_meng: '/images/programs/prog-computer.jpg',
  plasma_microelectromechanical_systems_engineering_meng: '/images/programs/prog-plasma.jpg',
  plasma_microelectromechanical_systems_engineering_phd: '/images/programs/prog-plasma.jpg',
  env_ms: '/images/programs/prog-environmental.jpg',
  env_phd: '/images/programs/prog-environmental.jpg',
};

const MIME_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.gif': 'image/gif',
  '.svg': 'image/svg+xml',
  '.ico': 'image/x-icon',
  '.pdf': 'application/pdf',
  '.webp': 'image/webp',
};

function escapeHtml(val) {
  if (val === null || val === undefined) return '';
  return String(val)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

// Built-in lightweight EJS template renderer (Zero npm dependencies required)
function renderView(viewName, locals, baseDir = path.join(__dirname, 'views')) {
  const filePath = path.resolve(baseDir, viewName.endsWith('.ejs') ? viewName : `${viewName}.ejs`);
  const template = fs.readFileSync(filePath, 'utf8');
  const currentDir = path.dirname(filePath);

  let code = 'let __out = "";\nwith (__locals) {\n';
  const regex = /<%([=-])?([\s\S]*?)%>/g;
  let cursor = 0;
  let match;

  while ((match = regex.exec(template)) !== null) {
    const textSlice = template.slice(cursor, match.index);
    if (textSlice) {
      code += `__out += ${JSON.stringify(textSlice)};\n`;
    }
    const mode = match[1];
    const expr = match[2].trim();

    if (mode === '=') {
      code += `__out += __escape(${expr});\n`;
    } else if (mode === '-') {
      code += `__out += ((${expr}) ?? "");\n`;
    } else {
      code += `${expr}\n`;
    }
    cursor = match.index + match[0].length;
  }

  const tail = template.slice(cursor);
  if (tail) {
    code += `__out += ${JSON.stringify(tail)};\n`;
  }
  code += '}\nreturn __out;';

  const include = (incName, extra = {}) =>
    renderView(incName, { ...locals, ...extra }, currentDir);

  const fn = new Function('__locals', '__escape', code);
  return fn({ ...locals, include }, escapeHtml);
}

function parseCookies(cookieHeader = '') {
  const cookies = {};
  cookieHeader.split(';').forEach((pair) => {
    const idx = pair.indexOf('=');
    if (idx > -1) {
      const k = pair.slice(0, idx).trim();
      const v = decodeURIComponent(pair.slice(idx + 1).trim());
      cookies[k] = v;
    }
  });
  return cookies;
}

function readJsonBody(req) {
  return new Promise((resolve) => {
    if (req.body && typeof req.body === 'object') return resolve(req.body);
    let raw = '';
    req.on('data', (chunk) => {
      raw += chunk;
      if (raw.length > 1e6) req.destroy();
    });
    req.on('end', () => {
      try {
        resolve(raw ? JSON.parse(raw) : {});
      } catch {
        resolve({});
      }
    });
    req.on('error', () => resolve({}));
  });
}

async function requestHandler(req, res) {
  try {
    const parsedUrl = new URL(req.url || '/', `http://${req.headers.host || 'localhost'}`);
    const pathname = decodeURIComponent(parsedUrl.pathname);

    // 1. Serve static files from /public
    if (req.method === 'GET' || req.method === 'HEAD') {
      const safeRelPath = path.normalize(pathname).replace(/^(\.\.(\/|\\|$))+/, '');
      const staticPath = path.join(__dirname, 'public', safeRelPath);
      if (
        staticPath.startsWith(path.join(__dirname, 'public')) &&
        fs.existsSync(staticPath) &&
        fs.statSync(staticPath).isFile()
      ) {
        const ext = path.extname(staticPath).toLowerCase();
        res.statusCode = 200;
        res.setHeader('Content-Type', MIME_TYPES[ext] || 'application/octet-stream');
        res.setHeader('Cache-Control', 'public, max-age=3600');
        fs.createReadStream(staticPath).pipe(res);
        return;
      }
    }

    // 2. Language & Template Helpers
    const cookies = parseCookies(req.headers.cookie);
    const queryLang = parsedUrl.searchParams.get('lang');
    let lang = queryLang || cookies.locale || 'th';
    if (!['th', 'en'].includes(lang)) lang = 'th';

    if (queryLang && ['th', 'en'].includes(queryLang)) {
      res.setHeader('Set-Cookie', `locale=${lang}; Path=/; Max-Age=31536000; HttpOnly; SameSite=Lax`);
    }

    const t = (key) => {
      const cleanKey = key.replace(/^site\./, '');
      return (i18n[lang] && i18n[lang][cleanKey]) || cleanKey;
    };

    const translateField = (item, key) => {
      if (!item) return '';
      const val = lang === 'en' && item[`${key}_en`] !== undefined ? item[`${key}_en`] : item[key];
      if (Array.isArray(val)) {
        return '<ul class="list-disc pl-5 space-y-1"><li>' + val.join('</li><li>') + '</li></ul>';
      }
      return val || '';
    };

    const baseLocals = {
      locale: lang,
      th: lang === 'th',
      currentPath: pathname,
      t,
      translateField,
    };

    const sendHtml = (view, data = {}, status = 200) => {
      const html = renderView(view, { ...baseLocals, ...data });
      res.statusCode = status;
      res.setHeader('Content-Type', 'text/html; charset=utf-8');
      res.end(html);
    };

    const sendJson = (obj, status = 200) => {
      res.statusCode = status;
      res.setHeader('Content-Type', 'application/json; charset=utf-8');
      res.end(JSON.stringify(obj));
    };

    // Route: Home Page (/)
    if (req.method === 'GET' && pathname === '/') {
      const departments = {};
      const departmentCards = [];

      for (const [code, prog] of Object.entries(programs)) {
        const major = prog.major;
        const major_en = prog.major_en || major;
        if (major && !departments[major]) {
          departments[major] = major_en;
          departmentCards.push({
            code,
            major,
            major_en,
            logo: prog.img ? '/' + prog.img.replace(/^\//, '') : null,
            cover: majorCovers[code] || '/images/banner-programs.png',
            count: 1,
          });
        } else if (major) {
          const card = departmentCards.find((c) => c.major === major);
          if (card) card.count++;
        }
      }

      return sendHtml('home', {
        pageTitle: t('site.nav_title'),
        activeNav: 'home',
        programs,
        programCount: Object.keys(programs).length,
        departmentCards,
        categories,
        totalTheses: theses.length,
      });
    }

    // Route: Programs Index (/programs)
    if (req.method === 'GET' && (pathname === '/programs' || pathname === '/programs/')) {
      const optDegrees = [];
      const optDepartments = [];

      for (const prog of Object.values(programs)) {
        if (prog.degree && !optDegrees.includes(prog.degree)) {
          optDegrees.push(prog.degree);
        }
        if (prog.major && !optDepartments.includes(prog.major)) {
          optDepartments.push(prog.major);
        }
      }

      return sendHtml('programs', {
        pageTitle: t('site.nav_programs'),
        activeNav: 'programs',
        programs,
        optDegrees,
        optDepartments,
        majorCovers,
      });
    }

    // Route: Program Detail (/programs/:code)
    const progMatch = pathname.match(/^\/programs\/([^/]+)\/?$/);
    if (req.method === 'GET' && progMatch) {
      const code = progMatch[1];
      const program = programs[code];

      if (!program) {
        return sendHtml(
          'program-show',
          {
            pageTitle: 'Not Found',
            activeNav: 'programs',
            program: null,
            code,
            coverImg: '/images/banner-programs.png',
          },
          404
        );
      }

      return sendHtml('program-show', {
        pageTitle: baseLocals.th ? program.title : program.title_en || program.title,
        activeNav: 'programs',
        program,
        code,
        coverImg: majorCovers[code] || '/images/banner-programs.png',
      });
    }

    // Route: Research & Theses (/research)
    if (req.method === 'GET' && (pathname === '/research' || pathname === '/research/')) {
      return sendHtml('research', {
        pageTitle: t('site.research_title'),
        activeNav: 'research',
        categories,
        totalCount: theses.length,
      });
    }

    // Route: Scholarships (/scholarships)
    if (req.method === 'GET' && (pathname === '/scholarships' || pathname === '/scholarships/')) {
      return sendHtml('scholarships', {
        pageTitle: baseLocals.th ? 'ทุนการศึกษา' : 'Scholarships',
        activeNav: 'scholarships',
      });
    }

    // Route: Chatbot API (POST /api/chatbot/send-message)
    if (req.method === 'POST' && pathname === '/api/chatbot/send-message') {
      const body = await readJsonBody(req);
      const userMessage = String(body.message || '').trim().slice(0, 1000);
      if (!userMessage) {
        return sendJson({ success: false, message: 'Empty message' }, 400);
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

      return sendJson({ success: true, message: reply });
    }

    // 404 Fallback
    res.statusCode = 404;
    res.setHeader('Content-Type', 'text/plain; charset=utf-8');
    res.end('404 Not Found');
  } catch (err) {
    console.error('Server Error:', err);
    res.statusCode = 500;
    res.setHeader('Content-Type', 'text/plain; charset=utf-8');
    res.end('500 Internal Server Error: ' + err.message);
  }
}

if (require.main === module) {
  const server = http.createServer(requestHandler);
  server.listen(PORT, () => {
    console.log(`CMU Engineering Graduate Studies (Node.js + Tailwind CDN) running at http://localhost:${PORT}`);
  });
}

module.exports = requestHandler;
