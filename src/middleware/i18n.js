const { i18n } = require('../config/datasets');

function i18nMiddleware(req, res, next) {
  const queryLang = req.query.lang;
  let lang = queryLang || (req.cookies && req.cookies.locale) || 'th';
  if (!['th', 'en'].includes(lang)) {
    lang = 'th';
  }

  if (queryLang && ['th', 'en'].includes(queryLang)) {
    res.cookie('locale', lang, {
      path: '/',
      maxAge: 31536000 * 1000,
      httpOnly: true,
      sameSite: 'lax',
    });
  }

  const t = (key) => {
    const cleanKey = String(key || '').replace(/^site\./, '');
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

  res.locals.locale = lang;
  res.locals.th = lang === 'th';
  res.locals.currentPath = req.path;
  res.locals.activeNav = '';
  res.locals.pageTitle = t('site.nav_title');
  res.locals.t = t;
  res.locals.translateField = translateField;

  next();
}

module.exports = i18nMiddleware;
