// =========================================================================
// CMU Engineering Graduate Studies - Modern AI Chatbot Widget (Bilingual TH/EN)
// =========================================================================
(function () {
  'use strict';

  class GraduateChatbot {
    constructor() {
      this.isOpen = false;
      this.isLoading = false;
      this.messages = [];

      // Detect current language from <html lang="...">
      const docLang = (document.documentElement.lang || 'th').toLowerCase();
      this.isEn = docLang.startsWith('en');
      this.lang = this.isEn ? 'en' : 'th';

      this.strings = {
        launcherTitle: this.isEn
          ? 'Open chat with Polar AI Graduate Assistant'
          : 'เปิดหน้าต่างสอบถามข้อมูลกับ น้องพอลล่า AI ผู้ช่วยบัณฑิตศึกษา',
        launcherMain: this.isEn ? 'Polar AI Assistant' : 'น้องพอลล่า AI ผู้ช่วย',
        launcherSub: this.isEn ? 'Online' : 'ออนไลน์ พร้อมตอบ 24 ชม.',
        launcherBadge: 'Polar AI',
        headerTitle: this.isEn ? 'Polar AI Graduate Assistant' : 'น้องพอลล่า AI ผู้ช่วยบัณฑิตศึกษา',
        headerSubtitle: this.isEn
          ? 'Faculty of Engineering, Chiang Mai University'
          : 'คณะวิศวกรรมศาสตร์ มหาวิทยาลัยเชียงใหม่',
        onlinePill: 'Online',
        resetTitle: this.isEn ? 'Reset conversation' : 'เริ่มบทสนทนาใหม่',
        closeTitle: this.isEn ? 'Close chat' : 'ปิดหน้าต่างแชต',
        welcomeTitle: this.isEn ? "Hello! I'm Polar 👋" : 'สวัสดีครับ ผมน้องพอลล่า (Polar)! 👋',
        welcomeDesc: this.isEn
          ? "Graduate Studies AI Assistant, Faculty of Engineering, CMU.<br/>Ready to help you explore Master's & Doctoral programs, admissions, scholarships, and research theses.<br/><span style='display:inline-block; margin-top:8px; font-size:12px; color:#6861ac; font-weight:700;'>💬 Type your question below or click a quick topic</span>"
          : 'ผู้ช่วย AI ประจำหลักสูตรบัณฑิตศึกษา คณะวิศวกรรมศาสตร์ มช.<br/>พร้อมตอบคำถามเกี่ยวกับหลักสูตร ป.โท-เอก, การรับสมัคร, ทุนการศึกษา และคลังงานวิจัยครับ<br/><span style="display:inline-block; margin-top:8px; font-size:12px; color:#6861ac; font-weight:700;">💬 พิมพ์คำถามที่ต้องการทราบด้านล่างได้เลยครับ</span>',
        inputPlaceholder: this.isEn
          ? 'Ask a question, e.g. How to apply, Scholarships...'
          : 'พิมพ์คำถาม เช่น สมัครเรียนยังไง, ทุนมีอะไรบ้าง...',
        sendTitle: this.isEn ? 'Send message' : 'ส่งข้อความ',
        quickChips: this.isEn
          ? [
              { q: 'How to apply for graduate study?', label: '📝 How to apply?' },
              { q: 'What graduate programs are available?', label: '🎓 All 23 Programs' },
              { q: 'What scholarships are available?', label: '💰 Scholarships (CMUGS & TA/RA)' },
              { q: 'Explore graduate research and theses', label: '🔬 Research & Theses' },
              { q: '360 virtual laboratory tour', label: '🌐 Virtual Lab 360°' },
            ]
          : [
              { q: 'สมัครเรียน ป.โท-เอก อย่างไร?', label: '📝 สมัครเรียนอย่างไร?' },
              { q: 'มีหลักสูตรอะไรเปิดสอนบ้าง?', label: '🎓 หลักสูตรทั้งหมด 23 สาขา' },
              { q: 'มีทุนการศึกษาอะไรบ้าง?', label: '💰 ทุนการศึกษา CMUGS & TA/RA' },
              { q: 'ค้นหางานวิจัยและวิทยานิพนธ์', label: '🔬 คลังวิทยานิพนธ์ 2,044 เรื่อง' },
              { q: 'ชมห้องแล็บเสมือนจริง 360 องศา', label: '🌐 ชมแล็บ 360°' },
            ],
        errorFallback: this.isEn
          ? 'Sorry, the system is temporarily unavailable. You can browse all programs at [/programs](/programs) or visit CMU admissions at [https://admission.reg.cmu.ac.th/gpas/](https://admission.reg.cmu.ac.th/gpas/).'
          : 'ขออภัยครับ ขณะนี้ระบบขัดข้องชั่วคราว ท่านสามารถดูข้อมูลหลักสูตรได้ที่ [/programs](/programs) หรือสอบถามข้อมูลการรับสมัครที่ [https://admission.reg.cmu.ac.th/gpas/](https://admission.reg.cmu.ac.th/gpas/) ครับ',
        networkError: this.isEn
          ? '⚠️ Sorry, unable to connect to the server at the moment. Please explore our programs in the Programs menu or check scholarships in the Scholarships menu.'
          : '⚠️ ขออภัยครับ ไม่สามารถเชื่อมต่อกับเซิร์ฟเวอร์ได้ในขณะนี้ สามารถสืบค้นข้อมูลหลักสูตรได้ที่เมนูหลักสูตร หรือตรวจสอบทุนการศึกษาได้ที่เมนูทุนครับ',
      };

      this.init();
    }

    init() {
      this.createHTML();
      this.addStyles();
      this.attachEventListeners();
      this.exposeGlobalAPI();

      try {
        const urlParams = new URLSearchParams(window.location.search);
        if (urlParams.get('openChatbot') === 'true' || urlParams.get('chatbot') === '1') {
          setTimeout(() => this.toggle(true), 150);
        }
      } catch (e) {}
    }

    exposeGlobalAPI() {
      window.openGraduateChatbot = (query) => {
        if (!this.isOpen) this.toggle(true);
        if (query) {
          const input = document.getElementById('chatbot-input');
          if (input) {
            input.value = query;
            this.sendMessage();
          }
        }
      };
    }

    renderWelcomeCardHTML() {
      const chipsHTML = this.strings.quickChips
        .map(
          (c) =>
            `<button type="button" class="chatbot-quick-chip" data-query="${this.escapeHtml(
              c.q
            )}">${this.escapeHtml(c.label)}</button>`
        )
        .join('');

      return `
        <div id="chatbot-welcome-card" class="chatbot-welcome-card">
          <div class="welcome-avatar-wrap">
            <img src="/images/polar.jpg" alt="Polar AI" class="welcome-polar-img" />
          </div>
          <h4 class="welcome-title">${this.strings.welcomeTitle}</h4>
          <p class="welcome-desc">${this.strings.welcomeDesc}</p>
          <div class="chatbot-quick-chips-wrap">
            ${chipsHTML}
          </div>
        </div>
      `;
    }

    createHTML() {
      // Remove any existing container
      const existing = document.getElementById('chatbot-container');
      if (existing) existing.remove();

      const container = document.createElement('div');
      container.id = 'chatbot-container';
      container.innerHTML = `
        <!-- Floating Launcher Area -->
        <div id="chatbot-launcher" class="chatbot-launcher">
          <!-- Main Launcher Button (Pill on desktop, circle on mobile) -->
          <button id="chatbot-toggle" type="button" class="chatbot-toggle-btn" title="${this.escapeHtml(
            this.strings.launcherTitle
          )}">
            <div class="toggle-avatar">
              <img src="/images/polar.jpg" alt="Polar AI" class="toggle-polar-img" />
              <span class="toggle-pulse-ring"></span>
              <span class="toggle-status-dot"></span>
            </div>
            <div class="toggle-text-wrap">
              <span class="toggle-main-title">${this.escapeHtml(this.strings.launcherMain)}</span>
              <span class="toggle-sub-title"><span class="live-dot"></span> ${this.escapeHtml(
                this.strings.launcherSub
              )}</span>
            </div>
            <span class="toggle-badge">${this.escapeHtml(this.strings.launcherBadge)}</span>
          </button>
        </div>

        <!-- Chat Window -->
        <div id="chatbot-window" class="chatbot-window is-closed" aria-hidden="true">
          <!-- Header -->
          <div class="chatbot-header">
            <div class="chatbot-header-left">
              <div class="header-logo-badge">
                <img src="/images/polar.jpg" alt="Polar AI" class="header-polar-img" />
              </div>
              <div class="header-titles">
                <div class="header-main-title">
                  <h3>${this.escapeHtml(this.strings.headerTitle)}</h3>
                  <span class="online-pill">
                    <span class="pulse-green-dot"></span> ${this.escapeHtml(this.strings.onlinePill)}
                  </span>
                </div>
                <p class="header-subtitle">${this.escapeHtml(this.strings.headerSubtitle)}</p>
              </div>
            </div>

            <div class="chatbot-header-actions">
              <button id="chatbot-reset" type="button" class="header-action-btn" title="${this.escapeHtml(
                this.strings.resetTitle
              )}" aria-label="Reset conversation">
                <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 16 16">
                  <path fill-rule="evenodd" d="M8 3a5 5 0 1 0 4.546 2.914.5.5 0 0 1 .908-.417A6 6 0 1 1 8 2z"/>
                  <path d="M8 4.466V.534a.25.25 0 0 1 .41-.192l2.36 1.966c.12.1.12.284 0 .384L8.41 4.658A.25.25 0 0 1 8 4.466"/>
                </svg>
              </button>
              <button id="chatbot-close" type="button" class="header-action-btn close-btn" title="${this.escapeHtml(
                this.strings.closeTitle
              )}" aria-label="Close window">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" viewBox="0 0 16 16">
                  <path d="M2.146 2.854a.5.5 0 1 1 .708-.708L8 7.293l5.146-5.147a.5.5 0 0 1 .708.708L8.707 8l5.147 5.146a.5.5 0 0 1-.708.708L8 8.707l-5.146 5.147a.5.5 0 0 1-.708-.708L7.293 8z"/>
                </svg>
              </button>
            </div>
          </div>

          <!-- Messages Container -->
          <div id="chatbot-messages" class="chatbot-messages">
            <!-- Welcome Empty State -->
            ${this.renderWelcomeCardHTML()}
          </div>

          <!-- Input Footer -->
          <div class="chatbot-footer">
            <form id="chatbot-form" class="chatbot-form" onsubmit="return false;">
              <div class="chatbot-input-wrap">
                <input
                  id="chatbot-input"
                  type="text"
                  placeholder="${this.escapeHtml(this.strings.inputPlaceholder)}"
                  class="chatbot-input"
                  autocomplete="off"
                  maxlength="500"
                />
                <button id="chatbot-send" type="button" class="chatbot-send-btn" title="${this.escapeHtml(
                  this.strings.sendTitle
                )}" disabled>
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" viewBox="0 0 16 16">
                    <path d="M15.854.146a.5.5 0 0 1 .11.54l-5.8 14a.5.5 0 0 1-.928-.018L6.444 9.556.726 6.782a.5.5 0 0 1-.018-.928l14-5.8a.5.5 0 0 1 .54.11z"/>
                  </svg>
                </button>
              </div>
            </form>
          </div>
        </div>
      `;

      document.body.appendChild(container);
    }

    addStyles() {
      const styleId = 'chatbot-custom-styles';
      if (document.getElementById(styleId)) return;

      const style = document.createElement('style');
      style.id = styleId;
      style.textContent = `
        /* ================= BASE CONTAINER ================= */
        #chatbot-container {
          position: fixed;
          bottom: 24px;
          right: 24px;
          font-family: 'Plus Jakarta Sans', 'Noto Sans Thai', 'Sarabun', -apple-system, BlinkMacSystemFont, sans-serif;
          z-index: 99999;
          pointer-events: none;
        }

        #chatbot-container * {
          box-sizing: border-box;
          pointer-events: auto;
        }

        /* ================= LAUNCHER AREA ================= */
        .chatbot-launcher {
          display: flex;
          flex-direction: column;
          align-items: flex-end;
          gap: 10px;
          position: relative;
        }

        /* Main Launcher Pill Button */
        .chatbot-toggle-btn {
          display: inline-flex;
          align-items: center;
          gap: 12px;
          padding: 8px 18px 8px 10px;
          background: linear-gradient(135deg, #6861ac 0%, #4e488f 100%);
          border: 2px solid rgba(255, 255, 255, 0.85);
          border-radius: 9999px;
          color: #ffffff;
          cursor: pointer;
          box-shadow: 0 12px 32px rgba(104, 97, 172, 0.42), 0 2px 6px rgba(0, 0, 0, 0.08);
          transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
          text-decoration: none;
        }

        .chatbot-toggle-btn:hover {
          transform: translateY(-3px) scale(1.03);
          box-shadow: 0 18px 40px rgba(104, 97, 172, 0.55);
          background: linear-gradient(135deg, #5b54a0 0%, #3f397d 100%);
        }

        .toggle-avatar {
          position: relative;
          width: 44px;
          height: 44px;
          border-radius: 50%;
          background: #ffffff;
          display: flex;
          align-items: center;
          justify-content: center;
          border: 2px solid rgba(255, 255, 255, 0.95);
          box-shadow: 0 2px 8px rgba(0,0,0,0.15);
        }

        .toggle-polar-img {
          width: 100%;
          height: 100%;
          object-fit: cover;
          border-radius: 50%;
          display: block;
        }

        .toggle-pulse-ring {
          position: absolute;
          inset: -3px;
          border-radius: 50%;
          border: 2px solid #4ade80;
          opacity: 0.8;
          animation: pingPulse 2s cubic-bezier(0, 0, 0.2, 1) infinite;
        }

        .toggle-status-dot {
          position: absolute;
          bottom: 0px;
          right: 0px;
          width: 12px;
          height: 12px;
          border-radius: 50%;
          background: #22c55e;
          border: 2px solid #ffffff;
          box-shadow: 0 0 6px #22c55e;
        }

        @keyframes pingPulse {
          75%, 100% {
            transform: scale(1.35);
            opacity: 0;
          }
        }

        .toggle-text-wrap {
          display: flex;
          flex-direction: column;
          text-align: left;
        }

        .toggle-main-title {
          font-size: 13.5px;
          font-weight: 800;
          letter-spacing: -0.2px;
          line-height: 1.25;
        }

        .toggle-sub-title {
          font-size: 11px;
          color: rgba(255, 255, 255, 0.85);
          font-weight: 600;
          display: flex;
          align-items: center;
          gap: 5px;
          margin-top: 1px;
        }

        .live-dot {
          width: 6px;
          height: 6px;
          border-radius: 50%;
          background: #4ade80;
          display: inline-block;
          box-shadow: 0 0 6px #4ade80;
        }

        .toggle-badge {
          background: rgba(255, 255, 255, 0.2);
          border: 1px solid rgba(255, 255, 255, 0.35);
          padding: 3px 8px;
          border-radius: 9999px;
          font-size: 10px;
          font-weight: 800;
          letter-spacing: 0.5px;
          text-transform: uppercase;
        }

        /* ================= CHAT WINDOW ================= */
        .chatbot-window {
          position: fixed;
          bottom: 24px;
          right: 24px;
          width: 400px;
          max-width: calc(100vw - 32px);
          height: 620px;
          max-height: calc(100vh - 48px);
          background: #ffffff;
          border-radius: 28px;
          box-shadow: 0 24px 60px rgba(15, 23, 42, 0.25), 0 4px 16px rgba(104, 97, 172, 0.18);
          border: 1px solid rgba(226, 232, 240, 0.9);
          display: flex;
          flex-direction: column;
          overflow: hidden;
          transition: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);
          transform-origin: bottom right;
          z-index: 100000;
        }

        .chatbot-window.is-closed {
          opacity: 0;
          visibility: hidden;
          transform: scale(0.85) translateY(20px);
          pointer-events: none;
        }

        /* Header */
        .chatbot-header {
          background: linear-gradient(135deg, #6861ac 0%, #4e488f 100%);
          padding: 16px 18px;
          color: #ffffff;
          display: flex;
          align-items: center;
          justify-content: space-between;
          border-bottom: 1px solid rgba(255, 255, 255, 0.12);
        }

        .chatbot-header-left {
          display: flex;
          align-items: center;
          gap: 12px;
          min-width: 0;
        }

        .header-logo-badge {
          width: 42px;
          height: 42px;
          border-radius: 50%;
          background: #ffffff;
          display: flex;
          align-items: center;
          justify-content: center;
          border: 2px solid rgba(255, 255, 255, 0.9);
          overflow: hidden;
          flex-shrink: 0;
          box-shadow: 0 2px 8px rgba(0, 0, 0, 0.12);
        }

        .header-polar-img {
          width: 100%;
          height: 100%;
          object-fit: cover;
        }

        .header-titles {
          min-width: 0;
        }

        .header-main-title {
          display: flex;
          align-items: center;
          gap: 8px;
        }

        .header-main-title h3 {
          margin: 0;
          font-size: 14px;
          font-weight: 800;
          color: #ffffff;
          white-space: nowrap;
          overflow: hidden;
          text-overflow: ellipsis;
        }

        .online-pill {
          display: inline-flex;
          align-items: center;
          gap: 4px;
          background: rgba(34, 197, 94, 0.2);
          border: 1px solid rgba(74, 222, 128, 0.4);
          color: #bbf7d0;
          font-size: 10px;
          font-weight: 700;
          padding: 2px 6px;
          border-radius: 8px;
        }

        .pulse-green-dot {
          width: 5px;
          height: 5px;
          border-radius: 50%;
          background: #4ade80;
          display: inline-block;
          box-shadow: 0 0 5px #4ade80;
        }

        .header-subtitle {
          margin: 3px 0 0 0;
          font-size: 11px;
          color: rgba(255, 255, 255, 0.85);
          font-weight: 500;
          white-space: nowrap;
          overflow: hidden;
          text-overflow: ellipsis;
        }

        .chatbot-header-actions {
          display: flex;
          align-items: center;
          gap: 6px;
        }

        .header-action-btn {
          width: 32px;
          height: 32px;
          border-radius: 10px;
          border: none;
          background: rgba(255, 255, 255, 0.16);
          color: #ffffff;
          cursor: pointer;
          display: flex;
          align-items: center;
          justify-content: center;
          transition: all 0.2s ease;
        }

        .header-action-btn:hover {
          background: rgba(255, 255, 255, 0.3);
          transform: scale(1.05);
        }

        .header-action-btn.close-btn:hover {
          background: rgba(239, 68, 68, 0.8);
        }

        /* Messages Area */
        .chatbot-messages {
          flex: 1;
          padding: 16px;
          overflow-y: auto;
          display: flex;
          flex-direction: column;
          gap: 14px;
          background: #f8fafc;
          scroll-behavior: smooth;
        }

        .chatbot-messages::-webkit-scrollbar {
          width: 5px;
        }
        .chatbot-messages::-webkit-scrollbar-thumb {
          background: #cbd5e1;
          border-radius: 4px;
        }

        /* Welcome Card */
        .chatbot-welcome-card {
          text-align: center;
          padding: 18px 14px;
          background: #ffffff;
          border: 1px solid #e2e8f0;
          border-radius: 20px;
          box-shadow: 0 4px 16px rgba(15, 23, 42, 0.04);
        }

        .welcome-avatar-wrap {
          width: 76px;
          height: 76px;
          margin: 0 auto 10px;
          border-radius: 50%;
          background: #ffffff;
          border: 3px solid #6861ac;
          display: flex;
          align-items: center;
          justify-content: center;
          overflow: hidden;
          box-shadow: 0 6px 20px rgba(104, 97, 172, 0.22);
          padding: 2px;
        }

        .welcome-polar-img {
          width: 100%;
          height: 100%;
          object-fit: cover;
          border-radius: 50%;
        }

        .welcome-title {
          font-size: 15px;
          font-weight: 800;
          color: #1e1b4b;
          margin: 0 0 6px;
        }

        .welcome-desc {
          font-size: 12.5px;
          color: #475569;
          line-height: 1.6;
          margin: 0 0 12px;
        }

        .chatbot-quick-chips-wrap {
          display: flex;
          flex-wrap: wrap;
          gap: 6px;
          justify-content: center;
          margin-top: 10px;
          padding-top: 10px;
          border-t: 1px dashed #e2e8f0;
        }

        .chatbot-quick-chip {
          border: 1px solid #d7d4ed;
          background: #f4f3fa;
          color: #564f93;
          border-radius: 12px;
          padding: 5px 10px;
          font-size: 11.5px;
          font-weight: 700;
          cursor: pointer;
          transition: all 0.2s ease;
          line-height: 1.3;
          text-align: left;
        }

        .chatbot-quick-chip:hover {
          background: #6861ac;
          border-color: #6861ac;
          color: #ffffff;
          transform: translateY(-1px);
          box-shadow: 0 3px 8px rgba(104, 97, 172, 0.25);
        }

        /* Message Bubbles */
        .chatbot-message {
          display: flex;
          gap: 8px;
          max-width: 88%;
          animation: messageFadeIn 0.25s ease-out;
        }

        @keyframes messageFadeIn {
          from {
            opacity: 0;
            transform: translateY(8px);
          }
          to {
            opacity: 1;
            transform: translateY(0);
          }
        }

        .chatbot-message.user {
          align-self: flex-end;
          flex-direction: row-reverse;
        }

        .chatbot-message.bot {
          align-self: flex-start;
        }

        .bot-avatar-badge {
          width: 30px;
          height: 30px;
          border-radius: 50%;
          border: 1.5px solid #6861ac;
          overflow: hidden;
          background: #ffffff;
          flex-shrink: 0;
          margin-top: 2px;
          box-shadow: 0 2px 6px rgba(104, 97, 172, 0.15);
        }

        .bot-avatar-img {
          width: 100%;
          height: 100%;
          object-fit: cover;
        }

        .chatbot-bubble {
          padding: 10px 14px;
          border-radius: 18px;
          font-size: 13px;
          line-height: 1.55;
          word-break: break-word;
        }

        .chatbot-message.user .chatbot-bubble {
          background: linear-gradient(135deg, #6861ac 0%, #4e488f 100%);
          color: #ffffff;
          border-bottom-right-radius: 4px;
          box-shadow: 0 4px 12px rgba(104, 97, 172, 0.25);
        }

        .chatbot-message.bot .chatbot-bubble {
          background: #ffffff;
          color: #1e293b;
          border: 1px solid #e2e8f0;
          border-bottom-left-radius: 4px;
          box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        }

        .chatbot-bubble a {
          color: #6861ac;
          font-weight: 700;
          text-decoration: underline;
        }

        .chatbot-bubble a:hover {
          color: #4e488f;
        }

        /* Typing Dots */
        .typing-dots {
          display: flex;
          align-items: center;
          gap: 4px;
          padding: 4px 6px;
        }

        .typing-dots span {
          width: 6px;
          height: 6px;
          border-radius: 50%;
          background: #6861ac;
          opacity: 0.6;
          animation: typingDot 1.4s infinite ease-in-out;
        }

        .typing-dots span:nth-child(2) {
          animation-delay: 0.2s;
        }
        .typing-dots span:nth-child(3) {
          animation-delay: 0.4s;
        }

        @keyframes typingDot {
          0%, 60%, 100% {
            transform: translateY(0);
            opacity: 0.4;
          }
          30% {
            transform: translateY(-4px);
            opacity: 1;
          }
        }

        /* Input Area */
        .chatbot-footer {
          padding: 12px 16px 14px;
          background: #ffffff;
          border-top: 1px solid #e2e8f0;
        }

        .chatbot-form {
          margin: 0;
        }

        .chatbot-input-wrap {
          display: flex;
          align-items: center;
          gap: 8px;
          background: #f1f5f9;
          border: 1.5px solid #cbd5e1;
          border-radius: 9999px;
          padding: 4px 6px 4px 16px;
          transition: all 0.2s ease;
        }

        .chatbot-input-wrap:focus-within {
          background: #ffffff;
          border-color: #6861ac;
          box-shadow: 0 0 0 3px rgba(104, 97, 172, 0.15);
        }

        .chatbot-input {
          flex: 1;
          border: none;
          background: transparent;
          font-size: 13px;
          color: #0f172a;
          outline: none;
          padding: 6px 0;
          font-family: inherit;
        }

        .chatbot-input::placeholder {
          color: #94a3b8;
          font-size: 12px;
        }

        .chatbot-send-btn {
          width: 36px;
          height: 36px;
          border-radius: 50%;
          border: none;
          background: linear-gradient(135deg, #6861ac 0%, #4e488f 100%);
          color: #ffffff;
          cursor: pointer;
          display: flex;
          align-items: center;
          justify-content: center;
          transition: all 0.2s ease;
          flex-shrink: 0;
        }

        .chatbot-send-btn:hover:not(:disabled) {
          transform: scale(1.08);
          box-shadow: 0 4px 12px rgba(104, 97, 172, 0.4);
        }

        .chatbot-send-btn:disabled {
          background: #cbd5e1;
          cursor: not-allowed;
          opacity: 0.6;
        }

        /* ================= MOBILE RESPONSIVE ================= */
        @media (max-width: 640px) {
          #chatbot-container {
            bottom: 16px;
            right: 16px;
          }

          .chatbot-toggle-btn {
            padding: 6px;
            border-radius: 50%;
          }

          .toggle-text-wrap,
          .toggle-badge {
            display: none !important;
          }

          .toggle-avatar {
            width: 48px;
            height: 48px;
          }

          .chatbot-window {
            position: fixed;
            bottom: 12px;
            right: 12px;
            left: 12px;
            width: calc(100vw - 24px);
            height: calc(100vh - 24px);
            max-height: 640px;
            border-radius: 24px;
          }
        }
      `;

      document.head.appendChild(style);
    }

    attachEventListeners() {
      const toggleBtn = document.getElementById('chatbot-toggle');
      const closeBtn = document.getElementById('chatbot-close');
      const resetBtn = document.getElementById('chatbot-reset');
      const sendBtn = document.getElementById('chatbot-send');
      const input = document.getElementById('chatbot-input');
      const messagesDiv = document.getElementById('chatbot-messages');

      // Toggle window
      if (toggleBtn) {
        toggleBtn.addEventListener('click', () => this.toggle());
      }
      if (closeBtn) {
        closeBtn.addEventListener('click', () => this.toggle(false));
      }

      // Reset conversation
      if (resetBtn) {
        resetBtn.addEventListener('click', () => this.resetConversation());
      }

      // Send triggers
      if (sendBtn) {
        sendBtn.addEventListener('click', () => this.sendMessage());
      }
      if (input) {
        input.addEventListener('input', () => {
          if (sendBtn) {
            sendBtn.disabled = !input.value.trim() || this.isLoading;
          }
        });

        input.addEventListener('keypress', (e) => {
          if (e.key === 'Enter') {
            e.preventDefault();
            this.sendMessage();
          }
        });
      }

      // Event delegation for Quick Chips
      if (messagesDiv) {
        messagesDiv.addEventListener('click', (e) => {
          const chip = e.target.closest('.chatbot-quick-chip');
          if (chip && chip.dataset.query) {
            if (input) {
              input.value = chip.dataset.query;
              this.sendMessage();
            }
          }
        });
      }
    }

    toggle(forceState) {
      const windowEl = document.getElementById('chatbot-window');
      const launcher = document.getElementById('chatbot-launcher');
      const input = document.getElementById('chatbot-input');

      this.isOpen = typeof forceState === 'boolean' ? forceState : !this.isOpen;

      if (this.isOpen) {
        windowEl.classList.remove('is-closed');
        windowEl.setAttribute('aria-hidden', 'false');
        if (launcher) launcher.style.display = 'none';
        setTimeout(() => {
          if (input) input.focus();
        }, 150);
      } else {
        windowEl.classList.add('is-closed');
        windowEl.setAttribute('aria-hidden', 'true');
        if (launcher) launcher.style.display = 'flex';
      }
    }

    resetConversation() {
      const messagesDiv = document.getElementById('chatbot-messages');
      if (!messagesDiv) return;

      messagesDiv.innerHTML = this.renderWelcomeCardHTML();
      this.messages = [];
      const input = document.getElementById('chatbot-input');
      if (input) {
        input.value = '';
        input.focus();
      }
    }

    async sendMessage() {
      const input = document.getElementById('chatbot-input');
      const sendBtn = document.getElementById('chatbot-send');
      const message = input.value.trim();

      if (!message || this.isLoading) return;

      this.addMessage('user', message);
      input.value = '';
      if (sendBtn) sendBtn.disabled = true;
      this.isLoading = true;
      this.showLoading();

      try {
        const response = await fetch('/api/chatbot/send-message', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ message, lang: this.lang }),
        });

        const data = await response.json();
        this.removeLoading();

        if (data.success && data.message) {
          this.addMessage('bot', data.message);
        } else {
          this.addMessage('bot', this.strings.errorFallback);
        }
      } catch (error) {
        console.error('Chatbot error:', error);
        this.removeLoading();
        this.addMessage('bot', this.strings.networkError);
      } finally {
        this.isLoading = false;
        if (input) input.focus();
      }
    }

    addMessage(type, text) {
      const messagesDiv = document.getElementById('chatbot-messages');
      if (!messagesDiv) return;

      // Remove welcome card on first user interaction
      const welcomeCard = document.getElementById('chatbot-welcome-card');
      if (welcomeCard) welcomeCard.remove();

      const messageDiv = document.createElement('div');
      messageDiv.className = `chatbot-message ${type}`;

      if (type === 'bot') {
        messageDiv.innerHTML = `
          <div class="bot-avatar-badge" title="Polar AI">
            <img src="/images/polar.jpg" alt="Polar AI" class="bot-avatar-img" />
          </div>
          <div class="chatbot-bubble">${this.formatText(text)}</div>
        `;
      } else {
        messageDiv.innerHTML = `
          <div class="chatbot-bubble">${this.escapeHtml(text)}</div>
        `;
      }

      messagesDiv.appendChild(messageDiv);
      this.scrollToBottom();
    }

    showLoading() {
      const messagesDiv = document.getElementById('chatbot-messages');
      if (!messagesDiv) return;

      const loadingDiv = document.createElement('div');
      loadingDiv.className = 'chatbot-message bot';
      loadingDiv.id = 'chatbot-loading';

      loadingDiv.innerHTML = `
        <div class="bot-avatar-badge" title="Polar AI">
          <img src="/images/polar.jpg" alt="Polar AI" class="bot-avatar-img" />
        </div>
        <div class="chatbot-bubble">
          <div class="typing-dots">
            <span></span><span></span><span></span>
          </div>
        </div>
      `;
      messagesDiv.appendChild(loadingDiv);
      this.scrollToBottom();
    }

    removeLoading() {
      const loading = document.getElementById('chatbot-loading');
      if (loading) loading.remove();
    }

    scrollToBottom() {
      const messagesDiv = document.getElementById('chatbot-messages');
      if (messagesDiv) {
        messagesDiv.scrollTop = messagesDiv.scrollHeight;
      }
    }

    escapeHtml(text) {
      const div = document.createElement('div');
      div.textContent = text || '';
      return div.innerHTML;
    }

    formatText(text) {
      let formatted = this.escapeHtml(text);

      // Markdown links: [text](url)
      const mdLinkRegex = /\[([^\]]+)\]\((https?:\/\/[^\s\)]+|\/[^\s\)]+)\)/g;
      formatted = formatted.replace(mdLinkRegex, (match, label, url) => {
        const isExternal = url.startsWith('http');
        return `<a href="${url}" ${isExternal ? 'target="_blank" rel="noopener noreferrer"' : ''}>${label} ↗</a>`;
      });

      // Plain URLs: https://...
      const urlRegex = /(?<!href="|">)(https?:\/\/[^\s<]+)/g;
      formatted = formatted.replace(urlRegex, (url) => {
        return `<a href="${url}" target="_blank" rel="noopener noreferrer">${url}</a>`;
      });

      // Internal paths: /programs, /scholarships, /research, /laboratory
      const pathRegex = /(?<!href=")(^|\s)(\/(programs|scholarships|research|laboratory))([^\s<]*)/g;
      formatted = formatted.replace(pathRegex, (match, prefix, path) => {
        return `${prefix}<a href="${path}">${path}</a>`;
      });

      // Bold text: **text**
      formatted = formatted.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');

      // Bullet points: • or -
      formatted = formatted.replace(/(?:^|\n)[•\-]\s+([^\n]+)/g, '<br/>• $1');

      // Newlines to <br/>
      formatted = formatted.replace(/\n/g, '<br/>');

      return formatted;
    }
  }

  // Initialize
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => new GraduateChatbot());
  } else {
    new GraduateChatbot();
  }
})();
