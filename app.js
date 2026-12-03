(function () {
  "use strict";

  const STORAGE_KEY = "tnpsc_partb_portal_v1";

  const SUBJECTS = [
    { key: "General Science", ta: "பொது அறிவியல்" },
    { key: "Geography", ta: "புவியியல்" },
    { key: "History & Culture", ta: "இந்திய வரலாறு & பண்பாடு" },
    { key: "Indian Polity", ta: "இந்திய அரசியலமைப்பு" },
    { key: "Indian Economy", ta: "இந்தியப் பொருளாதாரம்" },
    { key: "TN Heritage & INM", ta: "தமிழ்நாடு வரலாறு & தேசிய இயக்கம்" },
    { key: "Current Affairs & Schemes", ta: "நடப்பு நிகழ்வுகள் & திட்டங்கள்" },
    { key: "Aptitude & Mental Ability", ta: "திறனறிவு & மனக்கணக்கு" },
  ];

  const state = {
    store: loadStore(),
    activeView: "dashboard",
    paperFilter: "all",
    currentPaper: null,
    examLayout: "single", // "single" | "all"
    examLang: "both", // "both" | "en" | "ta"
    currentQIdx: 0,
    paletteFilter: "all",
    reviewPaperId: null,
    reviewFilter: "all",
    bookmarkSubjectFilter: "all",
  };

  function loadStore() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) {
        const parsed = JSON.parse(raw);
        return {
          inProgress: parsed.inProgress || {},
          completed: parsed.completed || {},
          bookmarks: parsed.bookmarks || {},
        };
      }
    } catch (_) {
      // Ignore corrupted local storage
    }
    return { inProgress: {}, completed: {}, bookmarks: {} };
  }

  function saveStore() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state.store));
    } catch (_) {
      // Ignore quota issues
    }
  }

  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function loadPaperScript(paperId) {
    window.EXAM_PAPERS_CACHE = window.EXAM_PAPERS_CACHE || {};
    if (window.EXAM_PAPERS_CACHE[paperId]) {
      return Promise.resolve(window.EXAM_PAPERS_CACHE[paperId]);
    }
    return new Promise((resolve, reject) => {
      const s = document.createElement("script");
      s.src = `data/${paperId}.js`;
      s.async = true;
      s.onload = () => {
        if (window.EXAM_PAPERS_CACHE[paperId]) {
          resolve(window.EXAM_PAPERS_CACHE[paperId]);
        } else {
          reject(new Error(`Paper data missing after loading ${paperId}.js`));
        }
      };
      s.onerror = () => reject(new Error(`Failed to load data/${paperId}.js`));
      document.head.appendChild(s);
    });
  }

  function getStrengthInfo(pct) {
    if (pct === null) {
      return { label: "Not Attempted", cls: "strength-none", fill: "" };
    }
    if (pct >= 75) {
      return { label: "Strong (வலிமை)", cls: "strength-strong", fill: "fill-strong" };
    }
    if (pct >= 50) {
      return { label: "Moderate (நடுத்தரம்)", cls: "strength-moderate", fill: "fill-moderate" };
    }
    return { label: "Weak (மேம்படுத்தவும்)", cls: "strength-weak", fill: "fill-weak" };
  }

  function switchView(viewName) {
    state.activeView = viewName;
    document.querySelectorAll(".view").forEach((el) => el.classList.remove("active"));
    document.getElementById(`view-${viewName}`).classList.add("active");

    document.querySelectorAll(".nav-pill").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.view === viewName);
    });

    if (viewName === "dashboard") {
      renderDashboard();
    } else if (viewName === "tracker") {
      renderTrackerView();
    } else if (viewName === "bookmarks") {
      renderBookmarksView();
    }
    window.scrollTo({ top: 0, behavior: "instant" });
  }

  function updateBookmarkBadges() {
    const count = Object.keys(state.store.bookmarks).length;
    document.getElementById("navBookmarkCount").textContent = count;
    const heroBm = document.getElementById("statBookmarks");
    if (heroBm) heroBm.textContent = count;
  }

  function getAggregateStats() {
    const completedList = Object.values(state.store.completed);
    const subjTotals = {};
    SUBJECTS.forEach((s) => {
      subjTotals[s.key] = { correct: 0, wrong: 0, skipped: 0, total: 0 };
    });
    const subtopicTotals = {};

    let totalMarksSum = 0;
    let totalCorrectAll = 0;
    let totalQsAll = 0;

    completedList.forEach((rec) => {
      totalMarksSum += rec.totalMarks;
      totalCorrectAll += rec.correctCount;
      totalQsAll += rec.totalCount;

      Object.entries(rec.subjectStats || {}).forEach(([subj, st]) => {
        if (!subjTotals[subj]) {
          subjTotals[subj] = { correct: 0, wrong: 0, skipped: 0, total: 0 };
        }
        subjTotals[subj].correct += st.correct;
        subjTotals[subj].wrong += st.wrong;
        subjTotals[subj].skipped += st.skipped;
        subjTotals[subj].total += st.total;
      });

      Object.entries(rec.subtopicStats || {}).forEach(([subt, st]) => {
        if (!subtopicTotals[subt]) {
          subtopicTotals[subt] = { correct: 0, total: 0, subject: st.subject };
        }
        subtopicTotals[subt].correct += st.correct;
        subtopicTotals[subt].total += st.total;
      });
    });

    return {
      completedCount: completedList.length,
      avgMarks: completedList.length ? (totalMarksSum / completedList.length).toFixed(1) : null,
      overallAcc: totalQsAll ? Math.round((totalCorrectAll / totalQsAll) * 100) : null,
      subjTotals,
      subtopicTotals,
    };
  }

  // ---------------- DASHBOARD ----------------
  function renderDashboard() {
    updateBookmarkBadges();
    const papers = window.PAPERS_INDEX || [];
    const agg = getAggregateStats();

    document.getElementById("statAttempted").textContent = `${agg.completedCount} / ${papers.length}`;
    document.getElementById("statAvgMarks").textContent = agg.avgMarks !== null ? agg.avgMarks : "—";
    document.getElementById("statAccuracy").textContent = agg.overallAcc !== null ? `${agg.overallAcc}%` : "—";

    // Render mini portion snapshot
    const miniGrid = document.getElementById("portionMiniGrid");
    miniGrid.innerHTML = SUBJECTS.map((s) => {
      const st = agg.subjTotals[s.key];
      const pct = st.total > 0 ? Math.round((st.correct / st.total) * 100) : null;
      const info = getStrengthInfo(pct);
      return `
        <div class="portion-mini-item">
          <div class="portion-mini-top">
            <span>${esc(s.key)}</span>
            <span class="strength-pill ${info.cls}">${pct !== null ? `${pct}%` : "—"}</span>
          </div>
          <div class="bar-track">
            <div class="bar-fill ${info.fill}" style="width:${pct ?? 0}%"></div>
          </div>
        </div>
      `;
    }).join("");

    // Render 25 papers grid
    const grid = document.getElementById("papersGrid");
    const filtered = papers.filter((p) => {
      const isDone = Boolean(state.store.completed[p.id]);
      const inProg = state.store.inProgress[p.id];
      const ansCount = inProg ? Object.keys(inProg.answers || {}).length : 0;
      if (state.paperFilter === "completed") return isDone;
      if (state.paperFilter === "inprogress") return !isDone && ansCount > 0;
      if (state.paperFilter === "pending") return !isDone && ansCount === 0;
      return true;
    });

    if (!filtered.length) {
      grid.innerHTML = `<div class="card"><p class="muted">No question papers match this filter.</p></div>`;
      return;
    }

    grid.innerHTML = filtered.map((p) => {
      const done = state.store.completed[p.id];
      const prog = state.store.inProgress[p.id];
      const ansCount = prog ? Object.keys(prog.answers || {}).length : 0;

      let statusTag = `<span class="status-tag status-pending">Not Started</span>`;
      let scoreSummary = "";
      let primaryBtn = `<button class="btn btn-primary btn-sm" data-action="start" data-paper="${p.id}">Start Exam</button>`;
      let secondaryBtn = "";

      if (done) {
        statusTag = `<span class="status-tag status-completed">Completed</span>`;
        scoreSummary = `<div class="paper-meta"><span><strong>Score:</strong> ${done.correctCount}/100 (${done.totalMarks}/150 Marks)</span><span><strong>Accuracy:</strong> ${done.correctCount}%</span></div>`;
        primaryBtn = `<button class="btn btn-primary btn-sm" data-action="review" data-paper="${p.id}">View Answers &amp; Explanations</button>`;
        secondaryBtn = `<button class="btn btn-ghost btn-sm" data-action="retake" data-paper="${p.id}">Retake</button>`;
      } else if (ansCount > 0) {
        statusTag = `<span class="status-tag status-inprogress">In Progress (${ansCount}/100)</span>`;
        primaryBtn = `<button class="btn btn-primary btn-sm" data-action="start" data-paper="${p.id}">Resume Exam</button>`;
      }

      return `
        <article class="paper-card">
          <div>
            <div class="paper-card-top">
              <span class="paper-code">${esc(p.code)}</span>
              ${statusTag}
            </div>
            <h4 class="paper-title">${esc(p.titleEn)}</h4>
            <p class="tamil-sub">${esc(p.titleTa)}</p>
            <div class="paper-meta">
              <span>100 Questions (Q.101–200)</span>
              <span>150 Marks</span>
              <span>${esc(p.difficulty)}</span>
              <span>No Timer</span>
            </div>
            ${scoreSummary}
          </div>
          <div class="paper-actions">
            ${primaryBtn}
            ${secondaryBtn}
          </div>
        </article>
      `;
    }).join("");
  }

  // ---------------- EXAM TAKING ----------------
  async function openExam(paperId, forceFresh = false) {
    try {
      const paper = await loadPaperScript(paperId);
      state.currentPaper = paper;
      if (forceFresh || !state.store.inProgress[paperId]) {
        state.store.inProgress[paperId] = {
          answers: {},
          currentIdx: 0,
          updatedAt: Date.now(),
        };
        saveStore();
      }
      state.currentQIdx = state.store.inProgress[paperId].currentIdx || 0;
      state.paletteFilter = "all";

      document.getElementById("examPaperCode").textContent = paper.code;
      document.getElementById("examPaperTitle").textContent = paper.titleEn;
      document.getElementById("examPaperTitleTa").textContent =
        `${paper.titleTa} | வினாக்கள்: 101–200 | மொத்த மதிப்பெண்கள்: 150`;

      switchView("exam");
      renderExamView();
    } catch (err) {
      alert(err.message);
    }
  }

  function getExamAnswers() {
    const p = state.currentPaper;
    if (!p) return {};
    const rec = state.store.inProgress[p.id];
    return rec ? rec.answers : {};
  }

  function setQuestionAnswer(qId, optLetter) {
    const p = state.currentPaper;
    if (!p) return;
    const rec = state.store.inProgress[p.id];
    if (optLetter) {
      rec.answers[qId] = optLetter;
    } else {
      delete rec.answers[qId];
    }
    rec.currentIdx = state.currentQIdx;
    rec.updatedAt = Date.now();
    saveStore();
    renderExamView();
  }

  function toggleBookmark(q, paperId) {
    if (state.store.bookmarks[q.id]) {
      delete state.store.bookmarks[q.id];
    } else {
      state.store.bookmarks[q.id] = {
        paperId,
        num: q.num,
        subject: q.subject,
        subtopic: q.subtopic,
      };
    }
    saveStore();
    updateBookmarkBadges();
  }

  function renderMatchBlock(langData) {
    if (!langData.match) return "";
    const leftLabels = ["(a)", "(b)", "(c)", "(d)"];
    const rightLabels = ["1.", "2.", "3.", "4."];
    const stripLeft = (s) => String(s ?? "").replace(/^\s*\([a-d]\)\s*/i, "");
    const stripRight = (s) => String(s ?? "").replace(/^\s*[1-4][.)]\s*/, "");
    const rows = [0, 1, 2, 3].map((i) => `
      <div class="match-row">
        <div class="match-col"><span class="match-key">${leftLabels[i]}</span><span>${esc(stripLeft(langData.match.left[i]))}</span></div>
        <div class="match-col"><span class="match-key">${rightLabels[i]}</span><span>${esc(stripRight(langData.match.right[i]))}</span></div>
      </div>
    `).join("");
    return `<div class="match-table">${rows}</div>`;
  }

  function renderOptionText(q, langData, optKey) {
    const val = langData.options[optKey];
    if (q.type === "match" && optKey !== "E") {
      const cells = String(val).trim().split(/\s+/).map((c) => `<span>${esc(c)}</span>`).join("");
      return `<div class="match-code-cells">${cells}</div>`;
    }
    return `<span>${esc(val)}</span>`;
  }

  function renderQuestionCardHtml(q, paperId, options = {}) {
    const {
      isReview = false,
      userAns = null,
      showLang = "both",
    } = options;
    const isBookmarked = Boolean(state.store.bookmarks[q.id]);

    const renderLangSection = (langCode) => {
      const langData = q[langCode];
      const isMatch = q.type === "match";
      const codeHdr = isMatch
        ? `<div class="match-code-header"><span></span><span>(a)</span><span>(b)</span><span>(c)</span><span>(d)</span></div>`
        : "";
      const optColsClass = isMatch || q.type === "ar" ? "options-grid single-col" : "options-grid";

      const optsHtml = ["A", "B", "C", "D", "E"].map((optKey) => {
        const classes = ["option-btn"];
        if (optKey === "E") classes.push("option-e");

        if (!isReview) {
          if (userAns === optKey) classes.push("selected");
        } else {
          if (optKey === q.ans) {
            classes.push("rev-correct");
          } else if (userAns === optKey && userAns !== q.ans) {
            classes.push("rev-wrong");
          }
        }

        return `
          <button type="button"
            class="${classes.join(" ")}"
            data-qid="${esc(q.id)}"
            data-opt="${optKey}"
            ${isReview ? "disabled" : ""}>
            <span class="opt-letter">(${optKey})</span>
            ${renderOptionText(q, langData, optKey)}
          </button>
        `;
      }).join("");

      return `
        <div class="q-lang-block q-lang-${langCode}">
          <div class="q-stem">${esc(langData.q)}</div>
          ${renderMatchBlock(langData)}
          ${codeHdr}
          <div class="${optColsClass}">
            ${optsHtml}
          </div>
        </div>
      `;
    };

    let langHtml = "";
    if (showLang === "both") {
      langHtml = renderLangSection("en") + renderLangSection("ta");
    } else if (showLang === "en") {
      langHtml = renderLangSection("en");
    } else {
      langHtml = renderLangSection("ta");
    }

    let reviewBadge = "";
    let expHtml = "";
    if (isReview) {
      const isCorrect = userAns === q.ans;
      const isSkipped = !userAns || userAns === "E";
      if (isCorrect) {
        reviewBadge = `<span class="strength-pill strength-strong">✓ Correct (+1.5)</span>`;
      } else if (isSkipped) {
        reviewBadge = `<span class="strength-pill strength-none">— ${userAns === "E" ? "Marked (E)" : "Unanswered"} (Correct: ${q.ans})</span>`;
      } else {
        reviewBadge = `<span class="strength-pill strength-weak">✕ Wrong (Your: ${userAns} | Ans: ${q.ans})</span>`;
      }

      const autoShowExp = !isCorrect;
      expHtml = `
        <div class="exp-box ${isCorrect ? "" : "exp-wrong"}" style="${autoShowExp ? "" : "display:none"}" id="exp-${esc(q.id)}">
          <div class="exp-title">${isCorrect ? "Explanation (விளக்கம்)" : "Short Explanation for Correct Answer (சரியான விடைக்கான விளக்கம்)"} — Option (${q.ans})</div>
          <div>${esc(q.expEn)}</div>
          <div class="exp-ta">${esc(q.expTa)}</div>
        </div>
        ${isCorrect ? `<div style="margin-top:10px;"><button class="btn btn-ghost btn-sm" data-toggle-exp="${esc(q.id)}">Show Explanation</button></div>` : ""}
      `;
    }

    return `
      <article class="q-card" id="card-${esc(q.id)}">
        <div class="q-card-header">
          <div class="q-num-group">
            <span class="q-num-pill">Q.${q.num} <small>(${q.seq}/100)</small></span>
            <span class="q-subject-tag">${esc(q.subject)} • ${esc(q.subtopic)}</span>
            ${reviewBadge}
          </div>
          <button type="button"
            class="q-bookmark-btn ${isBookmarked ? "bookmarked" : ""}"
            data-bookmark-qid="${esc(q.id)}"
            data-paper-id="${esc(paperId)}"
            aria-label="Bookmark question ${q.num}">
            <span>${isBookmarked ? "★" : "☆"}</span>
            <span>${isBookmarked ? "Bookmarked" : "Bookmark"}</span>
          </button>
        </div>
        ${langHtml}
        ${expHtml}
      </article>
    `;
  }

  function renderPaletteGrid(containerEl, questions, answers) {
    containerEl.innerHTML = questions.map((q, idx) => {
      const isAns = Boolean(answers[q.id]);
      const isBm = Boolean(state.store.bookmarks[q.id]);
      const isCur = idx === state.currentQIdx && state.examLayout === "single";

      if (state.paletteFilter === "unanswered" && isAns) return "";
      if (state.paletteFilter === "bookmarked" && !isBm) return "";

      const cls = ["pal-num"];
      if (isAns) cls.push("answered");
      if (isBm) cls.push("bookmarked");
      if (isCur) cls.push("current");
      return `<button type="button" class="${cls.join(" ")}" data-goto-idx="${idx}">${q.num}</button>`;
    }).join("");
  }

  function renderExamView() {
    const paper = state.currentPaper;
    if (!paper) return;
    const answers = getExamAnswers();
    const ansCount = Object.keys(answers).length;

    document.getElementById("examAnsweredBadge").textContent = `Answered: ${ansCount} / 100`;
    document.getElementById("paletteSummary").textContent = `${ansCount}/100`;

    // Sync segmented toggles
    document.querySelectorAll("#examLayoutToggle .seg-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.mode === state.examLayout);
    });
    document.querySelectorAll("#examLangToggle .seg-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.lang === state.examLang);
    });
    document.querySelectorAll(".palette-filters .pf-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.pfilter === state.paletteFilter);
    });

    const container = document.getElementById("examQuestionsContainer");
    const bottomBar = document.getElementById("examBottomBar");

    if (state.examLayout === "single") {
      const q = paper.questions[state.currentQIdx];
      container.innerHTML = renderQuestionCardHtml(q, paper.id, {
        isReview: false,
        userAns: answers[q.id] || null,
        showLang: state.examLang,
      });
      bottomBar.classList.remove("hidden");

      const bm = Boolean(state.store.bookmarks[q.id]);
      const bmBtn = document.getElementById("bottomBookmarkBtn");
      bmBtn.classList.toggle("bookmarked", bm);
      bmBtn.querySelector(".bm-icon").textContent = bm ? "★" : "☆";
      bmBtn.querySelector(".bm-txt").textContent = bm ? "Bookmarked" : "Bookmark";
      document.getElementById("prevQBtn").disabled = state.currentQIdx === 0;
      document.getElementById("nextQBtn").textContent =
        state.currentQIdx === paper.questions.length - 1 ? "Finish & Submit" : "Next →";
    } else {
      container.innerHTML = paper.questions.map((q) =>
        renderQuestionCardHtml(q, paper.id, {
          isReview: false,
          userAns: answers[q.id] || null,
          showLang: state.examLang,
        })
      ).join("");
      bottomBar.classList.add("hidden");
    }

    renderPaletteGrid(document.getElementById("desktopPaletteGrid"), paper.questions, answers);
    renderPaletteGrid(document.getElementById("modalPaletteGrid"), paper.questions, answers);
  }

  function openSubmitConfirmation() {
    const paper = state.currentPaper;
    if (!paper) return;
    const answers = getExamAnswers();
    const answered = Object.keys(answers).length;
    const unanswered = 100 - answered;
    const bookmarkedInPaper = paper.questions.filter((q) => state.store.bookmarks[q.id]).length;

    document.getElementById("submitDialogBody").innerHTML = `
      <p style="margin-bottom:10px;">You are about to submit <strong>${esc(paper.titleEn)}</strong>.</p>
      <div class="subtopic-item"><span>Answered Questions</span><strong>${answered} / 100</strong></div>
      <div class="subtopic-item"><span>Unanswered Questions</span><strong>${unanswered}</strong></div>
      <div class="subtopic-item"><span>Bookmarked for Later Check</span><strong>${bookmarkedInPaper}</strong></div>
      <p class="muted" style="margin-top:8px;">After submission, your score, strong/weak portions, and short explanations for wrong answers will appear immediately.</p>
    `;
    document.getElementById("submitDialog").showModal();
  }

  function submitCurrentExam() {
    const paper = state.currentPaper;
    if (!paper) return;
    const answers = { ...getExamAnswers() };

    let correctCount = 0;
    let wrongCount = 0;
    let skippedCount = 0;
    const subjectStats = {};
    const subtopicStats = {};

    SUBJECTS.forEach((s) => {
      subjectStats[s.key] = { correct: 0, wrong: 0, skipped: 0, total: 0 };
    });

    paper.questions.forEach((q) => {
      const userAns = answers[q.id] || null;
      const st = subjectStats[q.subject] || (subjectStats[q.subject] = { correct: 0, wrong: 0, skipped: 0, total: 0 });
      st.total += 1;

      if (!subtopicStats[q.subtopic]) {
        subtopicStats[q.subtopic] = { correct: 0, total: 0, subject: q.subject };
      }
      subtopicStats[q.subtopic].total += 1;

      if (!userAns || userAns === "E") {
        skippedCount += 1;
        st.skipped += 1;
      } else if (userAns === q.ans) {
        correctCount += 1;
        st.correct += 1;
        subtopicStats[q.subtopic].correct += 1;
      } else {
        wrongCount += 1;
        st.wrong += 1;
      }
    });

    const totalMarks = Number((correctCount * 1.5).toFixed(1));
    state.store.completed[paper.id] = {
      paperId: paper.id,
      code: paper.code,
      titleEn: paper.titleEn,
      answers,
      correctCount,
      wrongCount,
      skippedCount,
      totalCount: 100,
      totalMarks,
      subjectStats,
      subtopicStats,
      submittedAt: new Date().toISOString(),
    };
    delete state.store.inProgress[paper.id];
    saveStore();

    document.getElementById("submitDialog").close();
    openResultView(paper.id);
  }

  // ---------------- RESULT & REVIEW ----------------
  async function openResultView(paperId) {
    try {
      const paper = await loadPaperScript(paperId);
      state.currentPaper = paper;
      state.reviewPaperId = paperId;
      state.reviewFilter = "all";
      switchView("result");
      renderResultView();
    } catch (err) {
      alert(err.message);
    }
  }

  function renderResultView() {
    const paper = state.currentPaper;
    const rec = state.store.completed[state.reviewPaperId];
    if (!paper || !rec) return;

    const bmCount = paper.questions.filter((q) => state.store.bookmarks[q.id]).length;

    document.getElementById("resultSummaryCard").innerHTML = `
      <div class="card-head">
        <div>
          <span class="paper-code">${esc(paper.code)}</span>
          <h2 style="margin-top:6px;">${esc(paper.titleEn)} — Score Card</h2>
          <p class="tamil-sub">${esc(paper.titleTa)}</p>
        </div>
        <span class="strength-pill ${rec.correctCount >= 75 ? "strength-strong" : rec.correctCount >= 50 ? "strength-moderate" : "strength-weak"}">
          ${rec.correctCount >= 75 ? "Excellent Performance" : rec.correctCount >= 50 ? "Good Attempt – Push Higher" : "Needs Revision in Weak Portions"}
        </span>
      </div>
      <div class="result-metrics-grid">
        <div class="metric-tile"><strong>${rec.totalMarks} / 150</strong><span>Total Marks</span></div>
        <div class="metric-tile"><strong style="color:var(--green)">${rec.correctCount}</strong><span>Correct</span></div>
        <div class="metric-tile"><strong style="color:var(--red)">${rec.wrongCount}</strong><span>Wrong</span></div>
        <div class="metric-tile"><strong>${rec.skippedCount}</strong><span>Skipped / (E)</span></div>
        <div class="metric-tile"><strong style="color:var(--gold)">${bmCount}</strong><span>Bookmarked</span></div>
      </div>
    `;

    // Paper portion breakdown
    const portionRows = SUBJECTS.map((s) => {
      const st = rec.subjectStats[s.key] || { correct: 0, wrong: 0, skipped: 0, total: 0 };
      const pct = st.total ? Math.round((st.correct / st.total) * 100) : 0;
      const info = getStrengthInfo(pct);
      return `
        <div class="subject-row">
          <div class="subject-row-top">
            <div><strong>${esc(s.key)}</strong> <span class="muted">(${esc(s.ta)})</span></div>
            <div>
              <span>${st.correct}/${st.total} (${pct}%)</span>
              <span class="strength-pill ${info.cls}">${info.label}</span>
            </div>
          </div>
          <div class="bar-track"><div class="bar-fill ${info.fill}" style="width:${pct}%"></div></div>
        </div>
      `;
    }).join("");

    document.getElementById("resultPortionBreakdown").innerHTML = `
      <h3>Strong &amp; Weak Portions in This Paper</h3>
      <p class="muted" style="margin-bottom:10px;">Portions below 50% are flagged as Weak for targeted revision.</p>
      ${portionRows}
    `;

    // Filter counts
    document.querySelectorAll("#reviewFilterPills .filter-pill").forEach((btn) => {
      const f = btn.dataset.rfilter;
      btn.classList.toggle("active", f === state.reviewFilter);
      if (f === "all") btn.textContent = `All (100)`;
      if (f === "wrong") btn.textContent = `Wrong (${rec.wrongCount})`;
      if (f === "correct") btn.textContent = `Correct (${rec.correctCount})`;
      if (f === "unanswered") btn.textContent = `Skipped / (E) (${rec.skippedCount})`;
      if (f === "bookmarked") btn.textContent = `Bookmarked (${bmCount})`;
    });

    const filteredQs = paper.questions.filter((q) => {
      const u = rec.answers[q.id] || null;
      const isCorrect = u === q.ans;
      const isSkipped = !u || u === "E";
      if (state.reviewFilter === "wrong") return !isCorrect && !isSkipped;
      if (state.reviewFilter === "correct") return isCorrect;
      if (state.reviewFilter === "unanswered") return isSkipped;
      if (state.reviewFilter === "bookmarked") return Boolean(state.store.bookmarks[q.id]);
      return true;
    });

    const reviewList = document.getElementById("reviewList");
    if (!filteredQs.length) {
      reviewList.innerHTML = `<div class="card"><p class="muted">No questions match this filter.</p></div>`;
      return;
    }

    reviewList.innerHTML = filteredQs.map((q) =>
      renderQuestionCardHtml(q, paper.id, {
        isReview: true,
        userAns: rec.answers[q.id] || null,
        showLang: "both",
      })
    ).join("");
  }

  // ---------------- TRACKER VIEW ----------------
  function renderTrackerView() {
    const agg = getAggregateStats();
    const overallEl = document.getElementById("trackerOverallContent");
    const subjEl = document.getElementById("trackerSubjectsDetail");
    const subtEl = document.getElementById("trackerSubtopicsDetail");
    const histEl = document.getElementById("trackerHistoryTable");

    if (agg.completedCount === 0) {
      overallEl.innerHTML = `<p class="muted">Complete at least one question paper to unlock your strong &amp; weak portion analytics.</p>`;
      subjEl.innerHTML = `<p class="muted">No completed exams yet.</p>`;
      subtEl.innerHTML = `<p class="muted">No subtopic data yet.</p>`;
      histEl.innerHTML = `<p class="muted">No completed exam history yet.</p>`;
      return;
    }

    const sortedSubjects = SUBJECTS.map((s) => {
      const st = agg.subjTotals[s.key];
      const pct = st.total ? Math.round((st.correct / st.total) * 100) : 0;
      return { ...s, ...st, pct };
    }).sort((a, b) => a.pct - b.pct);

    const weakPortions = sortedSubjects.filter((x) => x.pct < 50);
    const strongPortions = sortedSubjects.filter((x) => x.pct >= 75);

    overallEl.innerHTML = `
      <div class="result-metrics-grid" style="grid-template-columns: repeat(4, 1fr);">
        <div class="metric-tile"><strong>${agg.completedCount} / 25</strong><span>Papers Completed</span></div>
        <div class="metric-tile"><strong>${agg.avgMarks} / 150</strong><span>Average Score</span></div>
        <div class="metric-tile"><strong>${agg.overallAcc}%</strong><span>Overall Accuracy</span></div>
        <div class="metric-tile"><strong>${weakPortions.length}</strong><span>Weak Portions (&lt;50%)</span></div>
      </div>
      <div style="margin-top:12px; display:flex; flex-wrap:wrap; gap:10px;">
        <div class="strength-pill strength-weak">Focus to Improve: ${weakPortions.length ? weakPortions.map((x) => esc(x.key)).join(", ") : "None! Keep going"}</div>
        <div class="strength-pill strength-strong">Strong Areas: ${strongPortions.length ? strongPortions.map((x) => esc(x.key)).join(", ") : "Building up"}</div>
      </div>
    `;

    subjEl.innerHTML = sortedSubjects.map((s) => {
      const info = getStrengthInfo(s.pct);
      return `
        <div class="subject-row">
          <div class="subject-row-top">
            <div>
              <strong>${esc(s.key)}</strong>
              <div class="tamil-sub">${esc(s.ta)} • Correct: ${s.correct} | Wrong: ${s.wrong} | Skipped: ${s.skipped}</div>
            </div>
            <div>
              <strong>${s.pct}%</strong>
              <span class="strength-pill ${info.cls}">${info.label}</span>
            </div>
          </div>
          <div class="bar-track"><div class="bar-fill ${info.fill}" style="width:${s.pct}%"></div></div>
        </div>
      `;
    }).join("");

    const subtopicList = Object.entries(agg.subtopicTotals).map(([name, st]) => ({
      name,
      subject: st.subject,
      correct: st.correct,
      total: st.total,
      pct: Math.round((st.correct / st.total) * 100),
    })).sort((a, b) => a.pct - b.pct);

    const weakestSub = subtopicList.filter((t) => t.pct < 75).slice(0, 8);
    const strongestSub = subtopicList.filter((t) => t.pct >= 75).slice(-6).reverse();

    subtEl.innerHTML = `
      <h4 style="margin-bottom:8px; color:var(--red);">Top Weak Subtopics (Revise First)</h4>
      ${weakestSub.length ? weakestSub.map((t) => `
        <div class="subtopic-item">
          <div><strong>${esc(t.name)}</strong> <span class="muted">(${esc(t.subject)})</span></div>
          <span class="strength-pill ${getStrengthInfo(t.pct).cls}">${t.correct}/${t.total} (${t.pct}%)</span>
        </div>
      `).join("") : `<p class="muted">No weak subtopics — great job!</p>`}
      <h4 style="margin:14px 0 8px; color:var(--green);">Top Strong Subtopics</h4>
      ${strongestSub.length ? strongestSub.map((t) => `
        <div class="subtopic-item">
          <div><strong>${esc(t.name)}</strong> <span class="muted">(${esc(t.subject)})</span></div>
          <span class="strength-pill ${getStrengthInfo(t.pct).cls}">${t.correct}/${t.total} (${t.pct}%)</span>
        </div>
      `).join("") : `<p class="muted">Complete more questions with &ge;75% accuracy to populate your strong subtopics.</p>`}
    `;

    const historyRows = Object.values(state.store.completed)
      .sort((a, b) => new Date(b.submittedAt) - new Date(a.submittedAt))
      .map((r) => `
        <tr>
          <td><strong>${esc(r.code)}</strong></td>
          <td>${esc(r.titleEn)}</td>
          <td>${r.correctCount}/100</td>
          <td><strong>${r.totalMarks}/150</strong></td>
          <td style="color:var(--red)">${r.wrongCount}</td>
          <td>${r.skippedCount}</td>
          <td><button class="btn btn-secondary btn-sm" data-action="review" data-paper="${r.paperId}">Review</button></td>
        </tr>
      `).join("");

    histEl.innerHTML = `
      <table class="history-table">
        <thead>
          <tr><th>Code</th><th>Paper</th><th>Correct</th><th>Marks</th><th>Wrong</th><th>Skipped/(E)</th><th>Action</th></tr>
        </thead>
        <tbody>${historyRows}</tbody>
      </table>
    `;
  }

  // ---------------- BOOKMARKS VAULT ----------------
  async function renderBookmarksView() {
    updateBookmarkBadges();
    const listEl = document.getElementById("bookmarksList");
    const selectEl = document.getElementById("bookmarkSubjectFilter");

    // Populate subject filter once
    if (selectEl.options.length <= 1) {
      SUBJECTS.forEach((s) => {
        const opt = document.createElement("option");
        opt.value = s.key;
        opt.textContent = `${s.key} (${s.ta})`;
        selectEl.appendChild(opt);
      });
    }
    selectEl.value = state.bookmarkSubjectFilter;

    const bmEntries = Object.entries(state.store.bookmarks);
    if (!bmEntries.length) {
      listEl.innerHTML = `<p class="muted">No bookmarked questions yet. Tap the ☆ Bookmark button on any question during an exam or review to save it here.</p>`;
      return;
    }

    const neededPaperIds = [...new Set(bmEntries.map(([, meta]) => meta.paperId))];
    listEl.innerHTML = `<p class="muted">Loading bookmarked questions...</p>`;

    try {
      await Promise.all(neededPaperIds.map(loadPaperScript));
    } catch (err) {
      listEl.innerHTML = `<p class="muted">${esc(err.message)}</p>`;
      return;
    }

    const filteredEntries = bmEntries.filter(([, meta]) =>
      state.bookmarkSubjectFilter === "all" || meta.subject === state.bookmarkSubjectFilter
    );

    if (!filteredEntries.length) {
      listEl.innerHTML = `<p class="muted">No bookmarked questions in this portion.</p>`;
      return;
    }

    listEl.innerHTML = filteredEntries.map(([qId, meta]) => {
      const paper = window.EXAM_PAPERS_CACHE[meta.paperId];
      const q = paper ? paper.questions.find((x) => x.id === qId) : null;
      if (!q) return "";
      return `
        <div class="q-card">
          <div class="q-card-header">
            <div class="q-num-group">
              <span class="paper-code">${esc(paper.code)}</span>
              <span class="q-num-pill">Q.${q.num}</span>
              <span class="q-subject-tag">${esc(q.subject)} • ${esc(q.subtopic)}</span>
            </div>
            <div style="display:flex; gap:8px; flex-wrap:wrap;">
              <button class="btn btn-secondary btn-sm" data-reveal-bm="${esc(q.id)}">Show Answer &amp; Explanation</button>
              <button class="q-bookmark-btn bookmarked" data-bookmark-qid="${esc(q.id)}" data-paper-id="${esc(paper.id)}">★ Remove</button>
            </div>
          </div>
          <div class="q-lang-block">
            <div class="q-stem">${esc(q.en.q)}</div>
            ${renderMatchBlock(q.en)}
            <div class="muted" style="font-size:0.86rem;">
              (A) ${esc(q.en.options.A)} &nbsp;|&nbsp; (B) ${esc(q.en.options.B)} &nbsp;|&nbsp; (C) ${esc(q.en.options.C)} &nbsp;|&nbsp; (D) ${esc(q.en.options.D)}
            </div>
          </div>
          <div class="q-lang-block q-lang-ta">
            <div class="q-stem">${esc(q.ta.q)}</div>
            ${renderMatchBlock(q.ta)}
            <div class="muted" style="font-size:0.86rem;">
              (A) ${esc(q.ta.options.A)} &nbsp;|&nbsp; (B) ${esc(q.ta.options.B)} &nbsp;|&nbsp; (C) ${esc(q.ta.options.C)} &nbsp;|&nbsp; (D) ${esc(q.ta.options.D)}
            </div>
          </div>
          <div class="exp-box" id="bm-exp-${esc(q.id)}" style="display:none;">
            <div class="exp-title">Correct Answer: (${q.ans}) — ${esc(q.en.options[q.ans])} / ${esc(q.ta.options[q.ans])}</div>
            <div>${esc(q.expEn)}</div>
            <div class="exp-ta">${esc(q.expTa)}</div>
          </div>
        </div>
      `;
    }).join("");
  }

  // ---------------- EVENT WIRING ----------------
  function bindEvents() {
    document.getElementById("brandHomeBtn").addEventListener("click", () => switchView("dashboard"));

    document.getElementById("topNav").addEventListener("click", (e) => {
      const btn = e.target.closest(".nav-pill");
      if (btn && btn.dataset.view) {
        switchView(btn.dataset.view);
      }
    });

    document.getElementById("openFullTrackerBtn").addEventListener("click", () => switchView("tracker"));

    document.getElementById("paperFilterPills").addEventListener("click", (e) => {
      const pill = e.target.closest(".filter-pill");
      if (!pill) return;
      state.paperFilter = pill.dataset.filter;
      document.querySelectorAll("#paperFilterPills .filter-pill").forEach((b) =>
        b.classList.toggle("active", b === pill)
      );
      renderDashboard();
    });

    // Delegate clicks across dashboard, tracker, result, exam, bookmarks
    document.addEventListener("click", (e) => {
      const actionBtn = e.target.closest("[data-action]");
      if (actionBtn) {
        const { action, paper } = actionBtn.dataset;
        if (action === "start") openExam(paper, false);
        if (action === "retake") openExam(paper, true);
        if (action === "review") openResultView(paper);
        return;
      }

      const optBtn = e.target.closest(".option-btn:not(:disabled)");
      if (optBtn && state.activeView === "exam") {
        setQuestionAnswer(optBtn.dataset.qid, optBtn.dataset.opt);
        return;
      }

      const bmBtn = e.target.closest("[data-bookmark-qid]");
      if (bmBtn) {
        const qId = bmBtn.dataset.bookmarkQid;
        const pId = bmBtn.dataset.paperId;
        const paper = window.EXAM_PAPERS_CACHE && window.EXAM_PAPERS_CACHE[pId];
        const q = paper ? paper.questions.find((x) => x.id === qId) : null;
        if (q) {
          toggleBookmark(q, pId);
        } else if (state.store.bookmarks[qId]) {
          delete state.store.bookmarks[qId];
          saveStore();
          updateBookmarkBadges();
        }
        if (state.activeView === "exam") renderExamView();
        else if (state.activeView === "result") renderResultView();
        else if (state.activeView === "bookmarks") renderBookmarksView();
        return;
      }

      const gotoBtn = e.target.closest("[data-goto-idx]");
      if (gotoBtn && state.currentPaper) {
        const idx = Number(gotoBtn.dataset.gotoIdx);
        state.currentQIdx = idx;
        if (state.store.inProgress[state.currentPaper.id]) {
          state.store.inProgress[state.currentPaper.id].currentIdx = idx;
          saveStore();
        }
        const dlg = document.getElementById("paletteDialog");
        if (dlg.open) dlg.close();
        renderExamView();
        if (state.examLayout === "all") {
          const q = state.currentPaper.questions[idx];
          const el = document.getElementById(`card-${q.id}`);
          if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
        } else {
          window.scrollTo({ top: 0, behavior: "smooth" });
        }
        return;
      }

      const toggleExpBtn = e.target.closest("[data-toggle-exp]");
      if (toggleExpBtn) {
        const box = document.getElementById(`exp-${toggleExpBtn.dataset.toggleExp}`);
        if (box) {
          const hidden = box.style.display === "none";
          box.style.display = hidden ? "block" : "none";
          toggleExpBtn.textContent = hidden ? "Hide Explanation" : "Show Explanation";
        }
        return;
      }

      const revealBmBtn = e.target.closest("[data-reveal-bm]");
      if (revealBmBtn) {
        const box = document.getElementById(`bm-exp-${revealBmBtn.dataset.revealBm}`);
        if (box) {
          const hidden = box.style.display === "none";
          box.style.display = hidden ? "block" : "none";
          revealBmBtn.textContent = hidden ? "Hide Answer" : "Show Answer & Explanation";
        }
      }
    });

    // Exam controls
    document.getElementById("exitExamBtn").addEventListener("click", () => switchView("dashboard"));

    document.getElementById("examLayoutToggle").addEventListener("click", (e) => {
      const btn = e.target.closest(".seg-btn");
      if (!btn) return;
      state.examLayout = btn.dataset.mode;
      renderExamView();
    });

    document.getElementById("examLangToggle").addEventListener("click", (e) => {
      const btn = e.target.closest(".seg-btn");
      if (!btn) return;
      state.examLang = btn.dataset.lang;
      renderExamView();
    });

    document.querySelectorAll(".palette-filters").forEach((pfWrap) => {
      pfWrap.addEventListener("click", (e) => {
        const btn = e.target.closest(".pf-btn");
        if (!btn) return;
        state.paletteFilter = btn.dataset.pfilter;
        renderExamView();
      });
    });

    document.getElementById("prevQBtn").addEventListener("click", () => {
      if (state.currentQIdx > 0) {
        state.currentQIdx -= 1;
        state.store.inProgress[state.currentPaper.id].currentIdx = state.currentQIdx;
        saveStore();
        renderExamView();
        window.scrollTo({ top: 0, behavior: "smooth" });
      }
    });

    document.getElementById("nextQBtn").addEventListener("click", () => {
      if (!state.currentPaper) return;
      if (state.currentQIdx < state.currentPaper.questions.length - 1) {
        state.currentQIdx += 1;
        state.store.inProgress[state.currentPaper.id].currentIdx = state.currentQIdx;
        saveStore();
        renderExamView();
        window.scrollTo({ top: 0, behavior: "smooth" });
      } else {
        openSubmitConfirmation();
      }
    });

    document.getElementById("clearQBtn").addEventListener("click", () => {
      if (!state.currentPaper) return;
      const q = state.currentPaper.questions[state.currentQIdx];
      setQuestionAnswer(q.id, null);
    });

    document.getElementById("bottomBookmarkBtn").addEventListener("click", () => {
      if (!state.currentPaper) return;
      const q = state.currentPaper.questions[state.currentQIdx];
      toggleBookmark(q, state.currentPaper.id);
      renderExamView();
    });

    // Palette modal & Submit modal
    document.getElementById("openPaletteBtn").addEventListener("click", () => {
      document.getElementById("paletteDialog").showModal();
    });
    document.getElementById("closePaletteDialogBtn").addEventListener("click", () => {
      document.getElementById("paletteDialog").close();
    });
    document.getElementById("submitExamTopBtn").addEventListener("click", openSubmitConfirmation);
    document.getElementById("submitExamSidebarBtn").addEventListener("click", openSubmitConfirmation);
    document.getElementById("submitFromModalBtn").addEventListener("click", () => {
      document.getElementById("paletteDialog").close();
      openSubmitConfirmation();
    });
    document.getElementById("cancelSubmitBtn").addEventListener("click", () => {
      document.getElementById("submitDialog").close();
    });
    document.getElementById("keepWritingBtn").addEventListener("click", () => {
      document.getElementById("submitDialog").close();
    });
    document.getElementById("confirmSubmitBtn").addEventListener("click", submitCurrentExam);

    // Result view controls
    document.getElementById("resultBackBtn").addEventListener("click", () => switchView("dashboard"));
    document.getElementById("resultToTrackerBtn").addEventListener("click", () => switchView("tracker"));
    document.getElementById("retakePaperBtn").addEventListener("click", () => {
      if (state.reviewPaperId) openExam(state.reviewPaperId, true);
    });

    document.getElementById("reviewFilterPills").addEventListener("click", (e) => {
      const pill = e.target.closest(".filter-pill");
      if (!pill) return;
      state.reviewFilter = pill.dataset.rfilter;
      renderResultView();
    });

    // Bookmarks & Tracker
    document.getElementById("bookmarkSubjectFilter").addEventListener("change", (e) => {
      state.bookmarkSubjectFilter = e.target.value;
      renderBookmarksView();
    });

    document.getElementById("resetProgressBtn").addEventListener("click", () => {
      if (confirm("Reset all completed exam scores, in-progress answers, and bookmarks?")) {
        state.store = { inProgress: {}, completed: {}, bookmarks: {} };
        saveStore();
        renderTrackerView();
        updateBookmarkBadges();
      }
    });
  }

  bindEvents();
  renderDashboard();
})();
