require('dotenv').config({ quiet: true });
const express = require('express');
const path = require('path');
const cookieParser = require('cookie-parser');

const i18nMiddleware = require('./src/middleware/i18n');
const pageRoutes = require('./src/routes/pageRoutes');
const apiRoutes = require('./src/routes/apiRoutes');

const app = express();
const PORT = process.env.PORT || 3000;

// View engine setup
app.set('views', path.join(__dirname, 'views'));
app.set('view engine', 'ejs');

// Standard Middlewares
app.use(express.json({ limit: '1mb' }));
app.use(express.urlencoded({ extended: true }));
app.use(cookieParser());

// Serve static assets from /public (no cache in dev to avoid stale client scripts)
app.use(express.static(path.join(__dirname, 'public'), {
  maxAge: process.env.NODE_ENV === 'production' ? '1h' : 0,
  setHeaders: (res, path) => {
    if (path.endsWith('.js') || path.endsWith('.css')) {
      res.setHeader('Cache-Control', 'no-cache, must-revalidate');
    }
  }
}));

// Language & Template Locals Middleware
app.use(i18nMiddleware);

// Routes
app.use('/', pageRoutes);
app.use('/api', apiRoutes);

// 404 Fallback
app.use((req, res) => {
  res.status(404).type('text/plain; charset=utf-8').send('404 Not Found');
});

// 500 Error Handler
app.use((err, req, res, next) => {
  console.error('Server Error:', err);
  res.status(500).type('text/plain; charset=utf-8').send('500 Internal Server Error: ' + err.message);
});

if (require.main === module) {
  app.listen(PORT, () => {
    console.log(`CMU Engineering Graduate Studies (Express.js + EJS + Tailwind CDN) running at http://localhost:${PORT}`);
  });
}

module.exports = app;
