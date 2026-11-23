const fs = require('fs');
const path = require('path');
const express = require('express');
const { programs, laboratories, categories, theses, majorCovers } = require('../config/datasets');

const router = express.Router();

function classifyStudyTime(dateStudy = '') {
  if (dateStudy.includes('เสาร์–อาทิตย์')) return 'weekend';
  if (dateStudy.includes('18.30') || dateStudy.includes('วันอาทิตย์')) return 'evening';
  return 'weekday';
}

function classifyFeeBucket(feeField) {
  const firstFee = Array.isArray(feeField) ? feeField[0] || '' : String(feeField || '');
  const match = firstFee.match(/ภาคการศึกษาละ\s*([\d,]+)/);
  if (!match) return { semFee: 0, feeBucket: '' };
  const semFee = Number(match[1].replace(/,/g, ''));
  let feeBucket = '';
  if (semFee <= 30000) feeBucket = 'le_30000';
  else if (semFee <= 40000) feeBucket = '30001_40000';
  else feeBucket = 'gt_40000';
  return { semFee, feeBucket };
}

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
  const th = res.locals.th;
  const optDegrees = [];
  const optDepartments = [];
  const programMeta = {};

  const optStudyTimes = [
    { value: 'weekday', label: th ? 'จันทร์–ศุกร์ (ในเวลาราชการ)' : 'Mon–Fri (Regular Hours)' },
    { value: 'weekend', label: th ? 'เสาร์–อาทิตย์ (นอกเวลาราชการ)' : 'Sat–Sun (Weekend)' },
    { value: 'evening', label: th ? 'ภาคค่ำ (จ./พ./ศ. เย็น และ อาทิตย์)' : 'Evening (Mon/Wed/Fri & Sun)' },
  ];

  const optFeeRanges = [
    { value: 'le_30000', label: th ? 'ไม่เกิน 30,000 บาท/เทอม' : '≤ 30,000 THB / Semester' },
    { value: '30001_40000', label: th ? '30,001 – 40,000 บาท/เทอม' : '30,001 – 40,000 THB / Semester' },
    { value: 'gt_40000', label: th ? 'มากกว่า 40,000 บาท/เทอม' : '> 40,000 THB / Semester' },
  ];

  for (const [code, prog] of Object.entries(programs)) {
    if (prog.degree && !optDegrees.includes(prog.degree)) {
      optDegrees.push(prog.degree);
    }
    if (prog.major && !optDepartments.includes(prog.major)) {
      optDepartments.push(prog.major);
    }

    const plans = Array.isArray(prog.plans) ? prog.plans : [];
    const normalizedPlans = plans.map((pl) => {
      const timeKey = classifyStudyTime(pl.date_study || '');
      const { semFee, feeBucket } = classifyFeeBucket(pl.fee);

      const creditText = th
        ? Array.isArray(pl.credit) ? pl.credit[0] : pl.credit || ''
        : pl.credit_en
          ? Array.isArray(pl.credit_en) ? pl.credit_en[0] : pl.credit_en
          : Array.isArray(pl.credit) ? pl.credit[0] : pl.credit || '';

      const dateStudyText = th
        ? pl.date_study || ''
        : pl.date_study_en || pl.date_study || '';

      const durationText = th
        ? pl.duration || ''
        : pl.duration_en || pl.duration || '';

      const feeText = th
        ? Array.isArray(pl.fee) ? pl.fee[0] : pl.fee || ''
        : pl.fee_en
          ? Array.isArray(pl.fee_en) ? pl.fee_en[0] : pl.fee_en
          : Array.isArray(pl.fee) ? pl.fee[0] : pl.fee || '';

      return {
        timeKey,
        semFee,
        feeBucket,
        creditText,
        dateStudyText,
        durationText,
        feeText,
      };
    });

    const uniqueDateStudyTexts = [...new Set(normalizedPlans.map((p) => p.dateStudyText).filter(Boolean))];
    const defaultPlan = normalizedPlans[0] || null;

    programMeta[code] = {
      plans: normalizedPlans,
      defaultSummary: defaultPlan
        ? {
            creditText: defaultPlan.creditText,
            dateStudyText: uniqueDateStudyTexts.join(' / ') || defaultPlan.dateStudyText,
            durationText: defaultPlan.durationText,
            feeText: defaultPlan.feeText,
          }
        : null,
    };
  }

  res.render('programs', {
    pageTitle: res.locals.t('site.nav_programs'),
    activeNav: 'programs',
    programs,
    optDegrees,
    optDepartments,
    optStudyTimes,
    optFeeRanges,
    programMeta,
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
    programs,
    majorCovers,
  });
});

// Route: Scholarships (/scholarships)
router.get('/scholarships', (req, res) => {
  res.render('scholarships', {
    pageTitle: res.locals.th ? 'ทุนการศึกษา' : 'Scholarships',
    activeNav: 'scholarships',
  });
});

// Route: Laboratory 360° Showcase (/laboratory)
router.get('/laboratory', (req, res) => {
  let labs = laboratories;
  try {
    const raw = fs.readFileSync(path.join(__dirname, '../data/laboratories.json'), 'utf8');
    labs = JSON.parse(raw);
  } catch (err) {
    labs = laboratories;
  }

  res.render('laboratory', {
    pageTitle: 'Laboratory 360°',
    activeNav: 'laboratory',
    laboratories: labs,
  });
});

module.exports = router;
