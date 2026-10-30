const express = require('express');
const { programs, categories, theses, majorCovers } = require('../config/datasets');

const router = express.Router();

// Route: Home Page (/)
router.get('/', (req, res) => {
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

  res.render('home', {
    pageTitle: res.locals.t('site.nav_title'),
    activeNav: 'home',
    programs,
    programCount: Object.keys(programs).length,
    departmentCards,
    categories,
    totalTheses: theses.length,
  });
});

// Route: Programs Index (/programs)
router.get('/programs', (req, res) => {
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

  res.render('programs', {
    pageTitle: res.locals.t('site.nav_programs'),
    activeNav: 'programs',
    programs,
    optDegrees,
    optDepartments,
    majorCovers,
  });
});

// Route: Program Detail (/programs/:code)
router.get('/programs/:code', (req, res) => {
  const { code } = req.params;
  const program = programs[code];

  if (!program) {
    return res.status(404).render('program-show', {
      pageTitle: 'Not Found',
      activeNav: 'programs',
      program: null,
      code,
      coverImg: '/images/banner-programs.png',
    });
  }

  res.render('program-show', {
    pageTitle: res.locals.th ? program.title : program.title_en || program.title,
    activeNav: 'programs',
    program,
    code,
    coverImg: majorCovers[code] || '/images/banner-programs.png',
  });
});

// Route: Research & Theses (/research)
router.get('/research', (req, res) => {
  res.render('research', {
    pageTitle: res.locals.t('site.research_title'),
    activeNav: 'research',
    categories,
    totalCount: theses.length,
  });
});

// Route: Scholarships (/scholarships)
router.get('/scholarships', (req, res) => {
  res.render('scholarships', {
    pageTitle: res.locals.th ? 'ทุนการศึกษา' : 'Scholarships',
    activeNav: 'scholarships',
  });
});

module.exports = router;
