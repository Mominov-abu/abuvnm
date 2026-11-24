document.addEventListener("DOMContentLoaded", () => {
    const TESTS = [
      {
        id: "math",
        subject: "Matematika",
        topic: "Algebra va geometriya",
        badge: "x²",
        level: "O‘rta daraja",
        description: "Mantiqiy fikrlash va hisoblash ko‘nikmalaringizni sinab ko‘ring.",
        questionCount: 30,
        durationMinutes: 45
      },
      {
        id: "physics",
        subject: "Fizika",
        topic: "Mexanika va elektr",
        badge: "Fiz",
        level: "O‘rta daraja",
        description: "Tabiat qonunlarini qanchalik yaxshi bilishingizni tekshiring.",
        questionCount: 25,
        durationMinutes: 40
      },
      {
        id: "uzbek",
        subject: "Ona tili",
        topic: "Grammatika va imlo",
        badge: "Aa",
        level: "Boshlang‘ich",
        description: "Savodxonlik va til qoidalari bo‘yicha bilimingizni mustahkamlang.",
        questionCount: 30,
        durationMinutes: 30
      },
      {
        id: "english",
        subject: "Ingliz tili",
        topic: "Grammar & Vocabulary",
        badge: "En",
        level: "O‘rta daraja",
        description: "Zamonlar, artikllar va so‘z boyligi bo‘yicha bilimingizni baholang.",
        questionCount: 30,
        durationMinutes: 35
      }
    ];
  
    const INITIAL_RESULTS = [
      {
        title: "Matematika · Algebra",
        date: "23.11.2026",
        correct: 27,
        total: 30,
        percent: 90,
        note: "Chiziqli va kvadrat tenglamalar bo‘yicha yuqori natija."
      },
      {
        title: "Ingliz tili · Grammar",
        date: "21.11.2026",
        correct: 24,
        total: 30,
        percent: 80,
        note: "Present Perfect va Conditionals mavzularini takrorlash tavsiya etiladi."
      },
      {
        title: "Fizika · Mexanika",
        date: "19.11.2026",
        correct: 20,
        total: 25,
        percent: 80,
        note: "Dinamika qonunlari bo‘yicha masalalar yaxshi ishlangan."
      }
    ];
  
    function buildQuestions(test) {
      return Array.from({ length: test.questionCount }, (_, idx) => {
        if (test.id === "math") {
          if (idx === 0) {
            return {
              prompt: "Tenglamani yeching:",
              expression: "3x + 7 = 22",
              options: ["x = 3", "x = 5", "x = 7", "x = 9"],
              correctIndex: 1
            };
          }
          const a = (idx % 5) + 2;
          const x = (idx % 7) + 2;
          const b = idx + 4;
          return {
            prompt: "Tenglamani yeching:",
            expression: `${a}x + ${b} = ${a * x + b}`,
            options: [`x = ${x - 1}`, `x = ${x}`, `x = ${x + 2}`, `x = ${x + 4}`],
            correctIndex: 1
          };
        }
        if (test.id === "physics") {
          const v = (idx + 2) * 5;
          const t = (idx % 4) + 2;
          const s = v * t;
          return {
            prompt: "Masalani yeching:",
            expression: `Jism ${v} m/s tezlik bilan ${t} s harakatlandi. Yo‘lni toping.`,
            options: [`${s - 10} m`, `${s} m`, `${s + 15} m`, `${s + 25} m`],
            correctIndex: 1
          };
        }
        if (test.id === "uzbek") {
          return {
            prompt: "Imlo jihatidan to‘g‘ri yozilgan so‘zni toping:",
            expression: `Savol #${idx + 1}: qaysi variant to‘g‘ri?`,
            options: ["muxokama", "muhokama", "muhoqama", "muxoqama"],
            correctIndex: 1
          };
        }
        return {
          prompt: "Choose the correct option:",
          expression: `She ____ to Tashkent every week. (#${idx + 1})`,
          options: ["go", "goes", "going", "gone"],
          correctIndex: 1
        };
      });
    }
  
    // Elementlar
    const dashboardView = document.getElementById("dashboardView");
    const examView = document.getElementById("examView");
  
    const cardsGrid = document.getElementById("testCardsGrid");
    const filterBar = document.getElementById("subjectFilters");
    const searchInput = document.getElementById("testSearch");
    const resultsBody = document.getElementById("resultsTableBody");
    const toggleAllBtn = document.getElementById("toggleAllResultsBtn");
  
    const modal = document.getElementById("appModal");
    const modalTitle = document.getElementById("modalTitle");
    const modalBody = document.getElementById("modalBody");
    const closeModalBtn = document.getElementById("closeModalBtn");
  
    // Holat
    let activeSubject = "all";
    let searchQuery = "";
    let showAllResults = false;
    let storedResults = JSON.parse(localStorage.getItem("sinov_results") || "[]");
  
    let examState = null;
    let timerId = null;
  
    function openModal(title, html) {
      modalTitle.textContent = title;
      modalBody.innerHTML = html;
      modal.hidden = false;
    }
  
    function closeModal() {
      modal.hidden = true;
    }
  
    closeModalBtn.addEventListener("click", closeModal);
    modal.addEventListener("click", (e) => {
      if (e.target === modal) closeModal();
    });
  
    function showDashboard() {
      clearInterval(timerId);
      examState = null;
      document.body.classList.remove("is-exam-mode");
      examView.hidden = true;
      dashboardView.hidden = false;
      renderStats();
      renderTestCards();
      renderResults();
      window.scrollTo({ top: 0, behavior: "smooth" });
    }
  
    function renderStats() {
      const all = [...storedResults, ...INITIAL_RESULTS];
      const count = 12 + storedResults.length;
      const avg = Math.round(all.reduce((acc, r) => acc + r.percent, 0) / all.length);
      const weeklyDone = Math.min(5, 3 + storedResults.length);
      const weeklyPct = Math.round((weeklyDone / 5) * 100);
      const left = Math.max(0, 5 - weeklyDone);
  
      document.getElementById("statTestsCount").textContent = String(count);
      document.getElementById("statAvgScore").textContent = `${avg}%`;
      document.getElementById("weeklyDoneText").textContent = String(weeklyDone);
      document.getElementById("weeklyFraction").textContent = `${weeklyDone} / 5 ta test`;
      document.getElementById("weeklyPercent").textContent = `${weeklyPct}%`;
      document.getElementById("weeklyBarFill").style.width = `${weeklyPct}%`;
      document.getElementById("weeklyNote").textContent =
        left === 0 ? "Haftalik maqsad bajarildi!" : `Yana ${left} ta test — maqsadga yetasiz.`;
    }
  
    function renderTestCards() {
      const q = searchQuery.trim().toLowerCase();
      const list = TESTS.filter((t) => {
        const okSub = activeSubject === "all" || t.subject === activeSubject;
        const okQ = !q || t.subject.toLowerCase().includes(q) || t.topic.toLowerCase().includes(q);
        return okSub && okQ;
      });
  
      cardsGrid.innerHTML = list.length
        ? list
            .map(
              (t) => `
            <article class="test-card">
              <div class="test-card__top">
                <div class="subject-badge">${t.badge}</div>
                <span class="level-badge">${t.level}</span>
              </div>
              <h3>${t.subject}</h3>
              <p class="test-card__sub">${t.topic}</p>
              <p class="test-card__desc">${t.description}</p>
              <div class="test-card__meta">${t.questionCount} ta savol · ${t.durationMinutes} daqiqa</div>
              <button type="button" class="btn btn--primary btn--full start-test-btn" data-test-id="${t.id}">
                Testni boshlash →
              </button>
            </article>
          `
            )
            .join("")
        : `<p>Mos test topilmadi.</p>`;
    }
  
    function renderResults() {
      const all = [...storedResults, ...INITIAL_RESULTS];
      const list = showAllResults ? all : all.slice(0, 3);
      resultsBody.innerHTML = list
        .map(
          (r, i) => `
          <tr>
            <td><strong>${r.title}</strong></td>
            <td>${r.date}</td>
            <td>${r.correct} / ${r.total}</td>
            <td><span class="score-pill">${r.percent}%</span></td>
            <td><button type="button" class="link-action" data-res-idx="${i}">Ko‘rish →</button></td>
          </tr>
        `
        )
        .join("");
      toggleAllBtn.textContent = showAllResults ? "Qisqartirish ↑" : "Barcha natijalar →";
    }
  
    // Imtihon logikasi
    function startExam(testId) {
      const test = TESTS.find((t) => t.id === testId) || TESTS[0];
      const questions = buildQuestions(test);
  
      examState = {
        test,
        questions,
        currentIndex: 0,
        answers: new Array(questions.length).fill(null),
        flagged: new Set(),
        remainingSeconds: test.durationMinutes * 60
      };
  
      document.body.classList.add("is-exam-mode");
      dashboardView.hidden = true;
      examView.hidden = false;
  
      document.getElementById("breadcrumbSubject").textContent = test.subject;
      document.getElementById("examSubjectTitle").textContent = test.subject;
      document.getElementById("examSubtitle").textContent =
        `${test.topic} · ${questions.length} ta savol · ${test.durationMinutes} daqiqa`;
      document.getElementById("desktopDurationSub").textContent = `${test.durationMinutes} daqiqadan`;
      document.getElementById("mobileDurationSub").textContent = `${test.durationMinutes} daqiqadan`;
  
      renderQuestion();
      startTimer();
      window.scrollTo({ top: 0, behavior: "smooth" });
    }
  
    function formatClock(sec) {
      const m = Math.floor(sec / 60);
      const s = sec % 60;
      return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
    }
  
    function startTimer() {
      clearInterval(timerId);
      const paint = () => {
        if (!examState) return;
        const t = formatClock(examState.remainingSeconds);
        document.getElementById("desktopTimerDisplay").textContent = t;
        document.getElementById("mobileTimerDisplay").textContent = t;
      };
      paint();
  
      timerId = setInterval(() => {
        if (!examState) return;
        examState.remainingSeconds -= 1;
        if (examState.remainingSeconds <= 0) {
          examState.remainingSeconds = 0;
          paint();
          finishExam(true);
          return;
        }
        paint();
      }, 1000);
    }
  
    function renderQuestion() {
      if (!examState) return;
      const { questions, currentIndex, answers, flagged } = examState;
      const total = questions.length;
      const q = questions[currentIndex];
      const selected = answers[currentIndex];
      const letters = ["A", "B", "C", "D"];
  
      document.getElementById("questionCounterPill").textContent = `${currentIndex + 1} / ${total}-savol`;
      document.getElementById("questionPrompt").textContent = q.prompt;
      document.getElementById("questionExpression").textContent = q.expression;
  
      const isFlagged = flagged.has(currentIndex);
      ["desktopFlagBtn", "mobileFlagBtn"].forEach((id) => {
        const btn = document.getElementById(id);
        btn.classList.toggle("is-flagged", isFlagged);
        btn.textContent = isFlagged ? "Belgilangan ★" : "Keyin ko‘rish uchun belgilash";
      });
  
      document.getElementById("optionsList").innerHTML = q.options
        .map((opt, idx) => {
          const active = selected === idx;
          return `
            <button type="button" class="option-item ${active ? "is-selected" : ""}" data-opt="${idx}">
              <span class="option-item__left">
                <span class="option-letter">${letters[idx]}</span>
                <span class="option-text">${opt}</span>
              </span>
              ${active ? `<span class="option-badge">Tanlangan</span>` : ""}
            </button>
          `;
        })
        .join("");
  
      document.getElementById("prevQuestionBtn").disabled = currentIndex === 0;
      document.getElementById("nextQuestionBtn").textContent =
        currentIndex === total - 1 ? "Yakunlash →" : "Keyingi savol →";
      document.getElementById("saveIndicator").textContent =
        selected !== null ? "Javob saqlandi" : "Javob tanlanmagan";
  
      const answeredCount = answers.filter((a) => a !== null).length;
      const unansweredCount = total - answeredCount;
      const pct = Math.round((answeredCount / total) * 100);
  
      document.getElementById("desktopAnsweredRatio").textContent = `${answeredCount} / ${total} ta javob`;
      document.getElementById("mobileAnsweredRatio").textContent = `${answeredCount} / ${total} ta javob`;
      document.getElementById("desktopProgressFill").style.width = `${pct}%`;
      document.getElementById("desktopRemainingText").textContent = `${unansweredCount} ta savol qoldi`;
  
      document.getElementById("answeredCountLabel").textContent = `${answeredCount} ta javob berilgan`;
      document.getElementById("unansweredCountLabel").textContent = `${unansweredCount} ta javobsiz`;
      document.getElementById("flaggedCountLabel").textContent =
        `${flagged.size} ta keyin ko‘rish uchun belgilangan`;
  
      document.getElementById("questionGrid").innerHTML = Array.from({ length: total }, (_, idx) => {
        const cls = ["q-cell"];
        if (answers[idx] !== null) cls.push("is-answered");
        if (flagged.has(idx)) cls.push("is-flagged");
        if (idx === currentIndex) cls.push("is-current");
        return `<button type="button" class="${cls.join(" ")}" data-q="${idx}">${idx + 1}</button>`;
      }).join("");
    }
  
    function finishExam(auto = false) {
      if (!examState) return;
      clearInterval(timerId);
  
      const { test, questions, answers } = examState;
      let correct = 0;
      questions.forEach((q, i) => {
        if (answers[i] === q.correctIndex) correct += 1;
      });
  
      const total = questions.length;
      const percent = Math.round((correct / total) * 100);
      const record = {
        title: `${test.subject} · ${test.topic.split(" ")[0]}`,
        date: new Date().toLocaleDateString("ru-RU"),
        correct,
        total,
        percent,
        note: auto
          ? "Vaqt tugagani sababli test avtomatik yakunlandi."
          : "Test muvaffaqiyatli yakunlandi."
      };
  
      storedResults = [record, ...storedResults];
      localStorage.setItem("sinov_results", JSON.stringify(storedResults));
  
      openModal(
        "Test yakunlandi",
        `
          <p><strong>Fan:</strong> ${test.subject}</p>
          <p><strong>To‘g‘ri javoblar:</strong> ${correct} / ${total}</p>
          <p><strong>Natija:</strong> <span class="score-pill">${percent}%</span></p>
          <button type="button" class="btn btn--primary btn--full" id="modalBackDashBtn" style="margin-top:12px;">
            Shaxsiy kabinetga qaytish
          </button>
        `
      );
  
      document.getElementById("modalBackDashBtn").addEventListener("click", () => {
        closeModal();
        showDashboard();
      });
    }
  
    // Hodisalar
    cardsGrid.addEventListener("click", (e) => {
      const btn = e.target.closest(".start-test-btn");
      if (btn) startExam(btn.dataset.testId);
    });
  
    filterBar.addEventListener("click", (e) => {
      const chip = e.target.closest(".chip");
      if (!chip) return;
      filterBar.querySelectorAll(".chip").forEach((c) => c.classList.remove("is-active"));
      chip.classList.add("is-active");
      activeSubject = chip.dataset.subject;
      renderTestCards();
    });
  
    searchInput.addEventListener("input", (e) => {
      searchQuery = e.target.value;
      renderTestCards();
    });
  
    toggleAllBtn.addEventListener("click", () => {
      showAllResults = !showAllResults;
      renderResults();
    });
  
    resultsBody.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-res-idx]");
      if (!btn) return;
      const all = [...storedResults, ...INITIAL_RESULTS];
      const item = all[Number(btn.dataset.resIdx)];
      if (item) {
        openModal(
          `${item.title} — Tahlil`,
          `<p><strong>Sana:</strong> ${item.date}</p><p><strong>Natija:</strong> ${item.correct} / ${item.total} (${item.percent}%)</p><p>${item.note}</p>`
        );
      }
    });
  
    document.getElementById("optionsList").addEventListener("click", (e) => {
      const opt = e.target.closest("[data-opt]");
      if (!opt || !examState) return;
      examState.answers[examState.currentIndex] = Number(opt.dataset.opt);
      renderQuestion();
    });
  
    document.getElementById("questionGrid").addEventListener("click", (e) => {
      const cell = e.target.closest("[data-q]");
      if (!cell || !examState) return;
      examState.currentIndex = Number(cell.dataset.q);
      renderQuestion();
    });
  
    const toggleFlag = () => {
      if (!examState) return;
      const i = examState.currentIndex;
      if (examState.flagged.has(i)) examState.flagged.delete(i);
      else examState.flagged.add(i);
      renderQuestion();
    };
  
    document.getElementById("desktopFlagBtn").addEventListener("click", toggleFlag);
    document.getElementById("mobileFlagBtn").addEventListener("click", toggleFlag);
  
    document.getElementById("prevQuestionBtn").addEventListener("click", () => {
      if (examState && examState.currentIndex > 0) {
        examState.currentIndex -= 1;
        renderQuestion();
      }
    });
  
    document.getElementById("nextQuestionBtn").addEventListener("click", () => {
      if (!examState) return;
      if (examState.currentIndex < examState.questions.length - 1) {
        examState.currentIndex += 1;
        renderQuestion();
      } else {
        finishExam(false);
      }
    });
  
    document.getElementById("finishExamBtn").addEventListener("click", () => finishExam(false));
    document.getElementById("exitExamBtn").addEventListener("click", showDashboard);
    document.getElementById("breadcrumbBackLink").addEventListener("click", (e) => {
      e.preventDefault();
      showDashboard();
    });
    document.getElementById("goDashboardTopBtn").addEventListener("click", showDashboard);
    document.getElementById("brandHomeLink").addEventListener("click", (e) => {
      e.preventDefault();
      showDashboard();
    });
  
    document.getElementById("openGuideBtn").addEventListener("click", (e) => {
      e.preventDefault();
      openModal(
        "Yo‘riqnoma",
        "<p>Fan kartasidagi <strong>Testni boshlash →</strong> tugmasini bosing, variantlarni belgilang va oxirida <strong>Testni yakunlash</strong> tugmasini tanlang.</p>"
      );
    });
  
    const showHelp = (e) => {
      e.preventDefault();
      openModal("Yordam markazi", "<p>Savol yoki texnik muammo bo‘lsa, testni qayta boshlashingiz yoki natijalarni tekshirishingiz mumkin.</p>");
    };
    document.getElementById("openHelpBtn").addEventListener("click", showHelp);
    document.getElementById("footerHelpLink").addEventListener("click", showHelp);
  
    renderStats();
    renderTestCards();
    renderResults();
  });