// document.addEventListener("DOMContentLoaded", () => {
//   const TESTS = [
//     {
//       id: "math",
//       subject: "Matematika",
//       topic: "Algebra va geometriya",
//       badge: "x²",
//       level: "O‘rta daraja",
//       description: "Mantiqiy fikrlash va hisoblash ko‘nikmalaringizni sinab ko‘ring.",
//       questionCount: 10,
//       durationMinutes: 15,
//       questions: [
//         { prompt: "Tenglamani yeching:", expression: "3x + 7 = 22", options: ["x = 3", "x = 5", "x = 7", "x = 9"], correctIndex: 1 },
//         { prompt: "Kvadrat tenglama ildizlarini toping:", expression: "x² − 16 = 0", options: ["x = ±2", "x = ±4", "x = ±8", "x = 16"], correctIndex: 1 },
//         { prompt: "Ifodani soddalashtiring:", expression: "5a + 3b − 2a + 4b", options: ["3a + 7b", "7a + b", "3a − b", "8a + 7b"], correctIndex: 0 },
//         { prompt: "Uchburchakning ichki burchaklari yig‘indisi nechaga teng?", expression: "180°", options: ["90°", "180°", "270°", "360°"], correctIndex: 1 },
//         { prompt: "Qiymatini hisoblang:", expression: "2⁴ + 3²", options: ["13", "25", "17", "22"], correctIndex: 1 },
//         { prompt: "Tenglamani yeching:", expression: "4(x − 2) = 12", options: ["x = 3", "x = 4", "x = 5", "x = 6"], correctIndex: 2 },
//         { prompt: "Kvadratning tomoni 6 sm bo‘lsa, yuzini toping:", expression: "S = a²", options: ["12 sm²", "24 sm²", "36 sm²", "48 sm²"], correctIndex: 2 },
//         { prompt: "200 ning 15% ini toping:", expression: "200 × 0.15", options: ["20", "25", "30", "35"], correctIndex: 2 },
//         { prompt: "Ifodani hisoblang:", expression: "√81 + √25", options: ["12", "13", "14", "16"], correctIndex: 2 },
//         { prompt: "Tenglamani yeching:", expression: "2x + 9 = 21", options: ["x = 4", "x = 5", "x = 6", "x = 7"], correctIndex: 2 }
//       ]
//     },
//     {
//       id: "physics",
//       subject: "Fizika",
//       topic: "Mexanika va elektr",
//       badge: "Fiz",
//       level: "O‘rta daraja",
//       description: "Tabiat qonunlarini qanchalik yaxshi bilishingizni tekshiring.",
//       questionCount: 10,
//       durationMinutes: 15,
//       questions: [
//         { prompt: "Kuchning SI tizimidagi birligi qaysi?", expression: "Nyuton (N)", options: ["Joul", "Nyuton", "Vatt", "Paskal"], correctIndex: 1 },
//         { prompt: "Jism 10 m/s tezlik bilan 4 s harakatlandi. Bosib o‘tgan yo‘lni toping:", expression: "S = v · t", options: ["14 m", "25 m", "40 m", "50 m"], correctIndex: 2 },
//         { prompt: "Om qonuni formulasi qaysi?", expression: "I = ?", options: ["U · R", "U / R", "R / U", "U + R"], correctIndex: 1 },
//         { prompt: "Quvvat birligi qaysi?", expression: "P = A / t", options: ["Vatt", "Amper", "Kulon", "Volt"], correctIndex: 0 },
//         { prompt: "Erkin tushish tezlanishi taxminan nechaga teng?", expression: "g ≈ ?", options: ["4.9 m/s²", "9.8 m/s²", "15 m/s²", "20 m/s²"], correctIndex: 1 },
//         { prompt: "Elektr zaryadi birligi qaysi?", expression: "q", options: ["Volt", "Kulon", "Om", "Genri"], correctIndex: 1 },
//         { prompt: "Massasi 5 kg bo‘lgan jismga 15 N kuch ta’sir etsa, tezlanishini toping:", expression: "a = F / m", options: ["2 m/s²", "3 m/s²", "5 m/s²", "10 m/s²"], correctIndex: 1 },
//         { prompt: "Bosim birligi qaysi?", expression: "p = F / S", options: ["Paskal", "Joul", "Nyuton", "Farad"], correctIndex: 0 },
//         { prompt: "Kuchlanish 12 V va qarshilik 4 Ω bo‘lsa, tok kuchini toping:", expression: "I = U / R", options: ["2 A", "3 A", "4 A", "48 A"], correctIndex: 1 },
//         { prompt: "Mexanik ish formulasi qaysi?", expression: "A = ?", options: ["F · s", "F / s", "m · g", "v / t"], correctIndex: 0 }
//       ]
//     },
//     {
//       id: "uzbek",
//       subject: "Ona tili",
//       topic: "Grammatika va imlo",
//       badge: "Aa",
//       level: "Boshlang‘ich",
//       description: "Savodxonlik va til qoidalari bo‘yicha bilimingizni mustahkamlang.",
//       questionCount: 10,
//       durationMinutes: 15,
//       questions: [
//         { prompt: "Imlo jihatidan to‘g‘ri yozilgan so‘zni toping:", expression: "Qaysi so‘z to‘g‘ri yozilgan?", options: ["muxokama", "muhokama", "muhoqama", "muxoqama"], correctIndex: 1 },
//         { prompt: "«Kitob» so‘zi qaysi so‘z turkumiga kiradi?", expression: "Kitob", options: ["Sifat", "Ot", "Ravish", "Fe’l"], correctIndex: 1 },
//         { prompt: "Imlo jihatidan to‘g‘ri variantni tanlang:", expression: "Qaysi variant to‘g‘ri?", options: ["tashkilotchi", "tashkilodchi", "tashkilatchi", "tashkilotch"], correctIndex: 0 },
//         { prompt: "«Chiroyli» qanday so‘z turkumi?", expression: "Chiroyli", options: ["Ot", "Sifat", "Son", "Olmosh"], correctIndex: 1 },
//         { prompt: "To‘g‘ri yozilgan so‘zni aniqlang:", expression: "Qaysi biri to‘g‘ri?", options: ["tajriba", "tajirba", "tajribaa", "tajribba"], correctIndex: 0 },
//         { prompt: "«Men, sen, u» qaysi so‘z turkumiga kiradi?", expression: "Men, sen, u", options: ["Olmosh", "Bog‘lovchi", "Ko‘makchi", "Undov"], correctIndex: 0 },
//         { prompt: "Imlo qoidasiga ko‘ra to‘g‘ri shaklni toping:", expression: "Qaysi biri to‘g‘ri?", options: ["xatolik", "xatoliq", "xatollik", "xatoliy"], correctIndex: 0 },
//         { prompt: "«Kecha, bugun, ertaga» qanday so‘zlar?", expression: "Kecha, bugun, ertaga", options: ["Payt ravishi", "O‘rin ravishi", "Sifat", "Son"], correctIndex: 0 },
//         { prompt: "To‘g‘ri yozilgan so‘zni belgilang:", expression: "Qaysi so‘z to‘g‘ri?", options: ["munosabat", "munosobat", "munasabat", "munosabatd"], correctIndex: 0 },
//         { prompt: "«O‘qimoq» so‘zi qaysi so‘z turkumi?", expression: "O‘qimoq", options: ["Ot", "Fe’l", "Sifat", "Ravish"], correctIndex: 1 }
//       ]
//     },
//     {
//       id: "english",
//       subject: "Ingliz tili",
//       topic: "Grammar & Vocabulary",
//       badge: "En",
//       level: "O‘rta daraja",
//       description: "Zamonlar, artikllar va so‘z boyligi bo‘yicha bilimingizni baholang.",
//       questionCount: 10,
//       durationMinutes: 15,
//       questions: [
//         { prompt: "Choose the correct verb form:", expression: "She ____ to school every day.", options: ["go", "goes", "going", "gone"], correctIndex: 1 },
//         { prompt: "Choose the correct article:", expression: "I saw ____ interesting book yesterday.", options: ["a", "an", "the", "no article"], correctIndex: 1 },
//         { prompt: "Choose the Past Simple form of 'buy':", expression: "buy → ?", options: ["buyed", "bought", "buys", "buying"], correctIndex: 1 },
//         { prompt: "Choose the correct preposition:", expression: "We have English ____ Monday.", options: ["in", "at", "on", "to"], correctIndex: 2 },
//         { prompt: "Choose the plural form of 'child':", expression: "child → ?", options: ["childs", "childrens", "children", "childes"], correctIndex: 2 },
//         { prompt: "Choose the correct word:", expression: "They ____ playing football now.", options: ["am", "is", "are", "be"], correctIndex: 2 },
//         { prompt: "Choose the opposite of 'fast':", expression: "fast ↔ ?", options: ["quick", "slow", "tall", "clean"], correctIndex: 1 },
//         { prompt: "Choose the correct pronoun:", expression: "This is ____ bag.", options: ["my", "me", "mine", "I"], correctIndex: 0 },
//         { prompt: "Choose the correct comparative form:", expression: "This test is ____ than the last one.", options: ["easy", "easier", "easiest", "more easy"], correctIndex: 1 },
//         { prompt: "Choose the correct question word:", expression: "____ do you live?", options: ["What", "Where", "Who", "Which"], correctIndex: 1 }
//       ]
//     }
//   ];

//   const INITIAL_RESULTS = [
//     {
//       title: "Matematika · Algebra",
//       date: "23.11.2026",
//       correct: 9,
//       total: 10,
//       percent: 90,
//       note: "Chiziqli va kvadrat tenglamalar bo‘yicha yuqori natija."
//     },
//     {
//       title: "Ingliz tili · Grammar",
//       date: "21.11.2026",
//       correct: 8,
//       total: 10,
//       percent: 80,
//       note: "Present Simple, artikllar va predloglar yaxshi ishlangan."
//     },
//     {
//       title: "Fizika · Mexanika",
//       date: "19.11.2026",
//       correct: 8,
//       total: 10,
//       percent: 80,
//       note: "SI birliklari va harakat formulalari bo‘yicha yaxshi ko‘rsatkich."
//     }
//   ];

//   const dashboardView = document.getElementById("dashboardView");
//   const examView = document.getElementById("examView");
//   const cardsGrid = document.getElementById("testCardsGrid");
//   const filterBar = document.getElementById("subjectFilters");
//   const searchInput = document.getElementById("testSearch");
//   const resultsBody = document.getElementById("resultsTableBody");
//   const toggleAllBtn = document.getElementById("toggleAllResultsBtn");

//   const modal = document.getElementById("appModal");
//   const modalTitle = document.getElementById("modalTitle");
//   const modalBody = document.getElementById("modalBody");
//   const closeModalBtn = document.getElementById("closeModalBtn");

//   let activeSubject = "all";
//   let searchQuery = "";
//   let showAllResults = false;
//   let storedResults = JSON.parse(localStorage.getItem("sinov_results") || "[]");

//   let examState = null;
//   let timerId = null;

//   function openModal(title, html) {
//     modalTitle.textContent = title;
//     modalBody.innerHTML = html;
//     modal.hidden = false;
//   }

//   function closeModal() {
//     modal.hidden = true;
//   }

//   closeModalBtn.addEventListener("click", closeModal);
//   modal.addEventListener("click", (e) => {
//     if (e.target === modal) closeModal();
//   });

//   function showDashboard(scrollTargetId = null) {
//     clearInterval(timerId);
//     examState = null;
//     document.body.classList.remove("is-exam-mode");
//     examView.hidden = true;
//     dashboardView.hidden = false;
//     renderStats();
//     renderTestCards();
//     renderResults();

//     if (scrollTargetId) {
//       const target = document.getElementById(scrollTargetId);
//       if (target) target.scrollIntoView({ behavior: "smooth" });
//     } else {
//       window.scrollTo({ top: 0, behavior: "smooth" });
//     }
//   }

//   function setActiveNav(linkId) {
//     document.querySelectorAll(".nav__link").forEach((el) => el.classList.remove("is-active"));
//     const activeEl = document.getElementById(linkId);
//     if (activeEl) activeEl.classList.add("is-active");
//   }

//   function renderStats() {
//     const all = [...storedResults, ...INITIAL_RESULTS];
//     const count = 12 + storedResults.length;
//     const avg = Math.round(all.reduce((sum, r) => sum + r.percent, 0) / all.length);
//     const weeklyDone = Math.min(5, 3 + storedResults.length);
//     const weeklyPct = Math.round((weeklyDone / 5) * 100);
//     const left = Math.max(0, 5 - weeklyDone);

//     document.getElementById("statTestsCount").textContent = String(count);
//     document.getElementById("statAvgScore").textContent = `${avg}%`;
//     document.getElementById("weeklyDoneText").textContent = String(weeklyDone);
//     document.getElementById("weeklyFraction").textContent = `${weeklyDone} / 5 ta test`;
//     document.getElementById("weeklyPercent").textContent = `${weeklyPct}%`;
//     document.getElementById("weeklyBarFill").style.width = `${weeklyPct}%`;
//     document.getElementById("weeklyNote").textContent =
//       left === 0 ? "Haftalik maqsad bajarildi!" : `Yana ${left} ta test — maqsadga yetasiz.`;
//   }

//   function renderTestCards() {
//     const q = searchQuery.trim().toLowerCase();
//     const list = TESTS.filter((t) => {
//       const okSub = activeSubject === "all" || t.subject === activeSubject;
//       const okQ =
//         !q ||
//         t.subject.toLowerCase().includes(q) ||
//         t.topic.toLowerCase().includes(q) ||
//         t.description.toLowerCase().includes(q);
//       return okSub && okQ;
//     });

//     cardsGrid.innerHTML = list.length
//       ? list
//           .map(
//             (t) => `
//           <article class="test-card">
//             <div class="test-card__top">
//               <div class="subject-badge">${t.badge}</div>
//               <span class="level-badge">${t.level}</span>
//             </div>
//             <h3>${t.subject}</h3>
//             <p class="test-card__sub">${t.topic}</p>
//             <p class="test-card__desc">${t.description}</p>
//             <div class="test-card__meta">${t.questionCount} ta savol · ${t.durationMinutes} daqiqa</div>
//             <button type="button" class="btn btn--primary btn--full start-test-btn" data-test-id="${t.id}">
//               Testni boshlash →
//             </button>
//           </article>
//         `
//           )
//           .join("")
//       : `<p>Mos test topilmadi.</p>`;
//   }

//   function renderResults() {
//     const all = [...storedResults, ...INITIAL_RESULTS];
//     const list = showAllResults ? all : all.slice(0, 3);
//     resultsBody.innerHTML = list
//       .map(
//         (r, i) => `
//         <tr>
//           <td><strong>${r.title}</strong></td>
//           <td>${r.date}</td>
//           <td>${r.correct} / ${r.total}</td>
//           <td><span class="score-pill">${r.percent}%</span></td>
//           <td><button type="button" class="link-action" data-res-idx="${i}">Ko‘rish →</button></td>
//         </tr>
//       `
//       )
//       .join("");
//     toggleAllBtn.textContent = showAllResults ? "Qisqartirish ↑" : "Barcha natijalar →";
//   }

//   function startExam(testId) {
//     const test = TESTS.find((t) => t.id === testId) || TESTS[0];
//     const questions = test.questions;

//     examState = {
//       test,
//       questions,
//       currentIndex: 0,
//       answers: new Array(questions.length).fill(null),
//       flagged: new Set(),
//       remainingSeconds: test.durationMinutes * 60
//     };

//     document.body.classList.add("is-exam-mode");
//     dashboardView.hidden = true;
//     examView.hidden = false;

//     document.getElementById("breadcrumbSubject").textContent = test.subject;
//     document.getElementById("examSubjectTitle").textContent = test.subject;
//     document.getElementById("examSubtitle").textContent =
//       `${test.topic} · ${questions.length} ta savol · ${test.durationMinutes} daqiqa`;
//     document.getElementById("desktopDurationSub").textContent = `${test.durationMinutes} daqiqadan`;
//     document.getElementById("mobileDurationSub").textContent = `${test.durationMinutes} daqiqadan`;

//     renderQuestion();
//     startTimer();
//     window.scrollTo({ top: 0, behavior: "smooth" });
//   }

//   function formatClock(sec) {
//     const m = Math.floor(sec / 60);
//     const s = sec % 60;
//     return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
//   }

//   function startTimer() {
//     clearInterval(timerId);
//     const paint = () => {
//       if (!examState) return;
//       const t = formatClock(examState.remainingSeconds);
//       document.getElementById("desktopTimerDisplay").textContent = t;
//       document.getElementById("mobileTimerDisplay").textContent = t;
//     };
//     paint();

//     timerId = setInterval(() => {
//       if (!examState) return;
//       examState.remainingSeconds -= 1;
//       if (examState.remainingSeconds <= 0) {
//         examState.remainingSeconds = 0;
//         paint();
//         finishExam(true);
//         return;
//       }
//       paint();
//     }, 1000);
//   }

//   function renderQuestion() {
//     if (!examState) return;
//     const { questions, currentIndex, answers, flagged } = examState;
//     const total = questions.length;
//     const q = questions[currentIndex];
//     const selected = answers[currentIndex];
//     const letters = ["A", "B", "C", "D"];

//     document.getElementById("questionCounterPill").textContent = `${currentIndex + 1} / ${total}-savol`;
//     document.getElementById("questionPrompt").textContent = q.prompt;
//     document.getElementById("questionExpression").textContent = q.expression;

//     const isFlagged = flagged.has(currentIndex);
//     ["desktopFlagBtn", "mobileFlagBtn"].forEach((id) => {
//       const btn = document.getElementById(id);
//       btn.classList.toggle("is-flagged", isFlagged);
//       btn.textContent = isFlagged ? "Belgilangan ★" : "Keyin ko‘rish uchun belgilash";
//     });

//     document.getElementById("optionsList").innerHTML = q.options
//       .map((opt, idx) => {
//         const active = selected === idx;
//         return `
//           <button type="button" class="option-item ${active ? "is-selected" : ""}" data-opt="${idx}">
//             <span class="option-item__left">
//               <span class="option-letter">${letters[idx]}</span>
//               <span class="option-text">${opt}</span>
//             </span>
//             ${active ? `<span class="option-badge">Tanlangan</span>` : ""}
//           </button>
//         `;
//       })
//       .join("");

//     document.getElementById("prevQuestionBtn").disabled = currentIndex === 0;
//     document.getElementById("nextQuestionBtn").textContent =
//       currentIndex === total - 1 ? "Yakunlash →" : "Keyingi savol →";
//     document.getElementById("saveIndicator").textContent =
//       selected !== null ? "Javob saqlandi" : "Javob tanlanmagan";

//     const answeredCount = answers.filter((a) => a !== null).length;
//     const unansweredCount = total - answeredCount;
//     const pct = Math.round((answeredCount / total) * 100);

//     document.getElementById("desktopAnsweredRatio").textContent = `${answeredCount} / ${total} ta javob`;
//     document.getElementById("mobileAnsweredRatio").textContent = `${answeredCount} / ${total} ta javob`;
//     document.getElementById("desktopProgressFill").style.width = `${pct}%`;
//     document.getElementById("desktopRemainingText").textContent = `${unansweredCount} ta savol qoldi`;

//     document.getElementById("answeredCountLabel").textContent = `${answeredCount} ta javob berilgan`;
//     document.getElementById("unansweredCountLabel").textContent = `${unansweredCount} ta javobsiz`;
//     document.getElementById("flaggedCountLabel").textContent =
//       `${flagged.size} ta keyin ko‘rish uchun belgilangan`;

//     document.getElementById("questionGrid").innerHTML = Array.from({ length: total }, (_, idx) => {
//       const cls = ["q-cell"];
//       if (answers[idx] !== null) cls.push("is-answered");
//       if (flagged.has(idx)) cls.push("is-flagged");
//       if (idx === currentIndex) cls.push("is-current");
//       return `<button type="button" class="${cls.join(" ")}" data-q="${idx}">${idx + 1}</button>`;
//     }).join("");
//   }

//   function finishExam(auto = false) {
//     if (!examState) return;
//     clearInterval(timerId);

//     const { test, questions, answers } = examState;
//     let correct = 0;
//     questions.forEach((q, i) => {
//       if (answers[i] === q.correctIndex) correct += 1;
//     });

//     const total = questions.length;
//     const percent = Math.round((correct / total) * 100);
//     const record = {
//       title: `${test.subject} · ${test.topic.split(" ")[0]}`,
//       date: new Date().toLocaleDateString("ru-RU"),
//       correct,
//       total,
//       percent,
//       note: auto
//         ? "Vaqt tugagani sababli test avtomatik yakunlandi."
//         : "Test muvaffaqiyatli yakunlandi."
//     };

//     storedResults = [record, ...storedResults];
//     localStorage.setItem("sinov_results", JSON.stringify(storedResults));

//     openModal(
//       "Test yakunlandi",
//       `
//         <p><strong>Fan:</strong> ${test.subject}</p>
//         <p><strong>To‘g‘ri javoblar:</strong> ${correct} / ${total}</p>
//         <p><strong>Natija:</strong> <span class="score-pill">${percent}%</span></p>
//         <button type="button" class="btn btn--primary btn--full" id="modalBackDashBtn" style="margin-top:12px;">
//           Shaxsiy kabinetga qaytish
//         </button>
//       `
//     );

//     document.getElementById("modalBackDashBtn").addEventListener("click", () => {
//       closeModal();
//       showDashboard("results");
//       setActiveNav("navResultsLink");
//     });
//   }

//   // Hodisalar
//   cardsGrid.addEventListener("click", (e) => {
//     const btn = e.target.closest(".start-test-btn");
//     if (btn) startExam(btn.dataset.testId);
//   });

//   filterBar.addEventListener("click", (e) => {
//     const chip = e.target.closest(".chip");
//     if (!chip) return;
//     filterBar.querySelectorAll(".chip").forEach((c) => c.classList.remove("is-active"));
//     chip.classList.add("is-active");
//     activeSubject = chip.dataset.subject;
//     renderTestCards();
//   });

//   searchInput.addEventListener("input", (e) => {
//     searchQuery = e.target.value;
//     renderTestCards();
//   });

//   toggleAllBtn.addEventListener("click", () => {
//     showAllResults = !showAllResults;
//     renderResults();
//   });

//   resultsBody.addEventListener("click", (e) => {
//     const btn = e.target.closest("[data-res-idx]");
//     if (!btn) return;
//     const all = [...storedResults, ...INITIAL_RESULTS];
//     const item = all[Number(btn.dataset.resIdx)];
//     if (item) {
//       openModal(
//         `${item.title} — Tahlil`,
//         `<p><strong>Sana:</strong> ${item.date}</p><p><strong>Natija:</strong> ${item.correct} / ${item.total} (${item.percent}%)</p><p>${item.note}</p>`
//       );
//     }
//   });

//   document.getElementById("optionsList").addEventListener("click", (e) => {
//     const opt = e.target.closest("[data-opt]");
//     if (!opt || !examState) return;
//     examState.answers[examState.currentIndex] = Number(opt.dataset.opt);
//     renderQuestion();
//   });

//   document.getElementById("questionGrid").addEventListener("click", (e) => {
//     const cell = e.target.closest("[data-q]");
//     if (!cell || !examState) return;
//     examState.currentIndex = Number(cell.dataset.q);
//     renderQuestion();
//   });

//   const toggleFlag = () => {
//     if (!examState) return;
//     const i = examState.currentIndex;
//     if (examState.flagged.has(i)) examState.flagged.delete(i);
//     else examState.flagged.add(i);
//     renderQuestion();
//   };

//   document.getElementById("desktopFlagBtn").addEventListener("click", toggleFlag);
//   document.getElementById("mobileFlagBtn").addEventListener("click", toggleFlag);

//   document.getElementById("prevQuestionBtn").addEventListener("click", () => {
//     if (examState && examState.currentIndex > 0) {
//       examState.currentIndex -= 1;
//       renderQuestion();
//     }
//   });

//   document.getElementById("nextQuestionBtn").addEventListener("click", () => {
//     if (!examState) return;
//     if (examState.currentIndex < examState.questions.length - 1) {
//       examState.currentIndex += 1;
//       renderQuestion();
//     } else {
//       finishExam(false);
//     }
//   });

//   document.getElementById("finishExamBtn").addEventListener("click", () => finishExam(false));
//   document.getElementById("exitExamBtn").addEventListener("click", () => showDashboard());
//   document.getElementById("breadcrumbBackLink").addEventListener("click", (e) => {
//     e.preventDefault();
//     showDashboard("tests");
//   });
//   document.getElementById("goDashboardTopBtn").addEventListener("click", () => showDashboard());
//   document.getElementById("brandHomeLink").addEventListener("click", (e) => {
//     e.preventDefault();
//     showDashboard();
//     setActiveNav("navTestsLink");
//   });

//   document.getElementById("navTestsLink").addEventListener("click", (e) => {
//     e.preventDefault();
//     setActiveNav("navTestsLink");
//     showDashboard("tests");
//   });

//   document.getElementById("navResultsLink").addEventListener("click", (e) => {
//     e.preventDefault();
//     setActiveNav("navResultsLink");
//     showDashboard("results");
//   });

//   document.getElementById("openGuideBtn").addEventListener("click", (e) => {
//     e.preventDefault();
//     openModal(
//       "Yo‘riqnoma",
//       `
//         <p><strong>1. Fan tanlash:</strong> Kerakli fan kartasidagi <em>Testni boshlash →</em> tugmasini bosing.</p>
//         <p><strong>2. Javob va belgilash:</strong> A/B/C/D variantni tanlang, shubhali savolni sariq rangda belgilang.</p>
//         <p><strong>3. Yakunlash:</strong> <em>Testni yakunlash</em> bosilgach, natija jadvalga qo‘shiladi.</p>
//       `
//     );
//   });

//   const showHelp = (e) => {
//     e.preventDefault();
//     openModal(
//       "Yordam markazi",
//       "<p>Savollarni yechishda muammo bo‘lsa, savol raqamlari orqali istalgan savolga o‘tib qayta tekshirishingiz mumkin.</p>"
//     );
//   };

//   document.getElementById("openHelpBtn").addEventListener("click", showHelp);
//   document.getElementById("footerHelpLink").addEventListener("click", showHelp);
//   document.getElementById("footerTermsLink").addEventListener("click", (e) => {
//     e.preventDefault();
//     openModal("Foydalanish shartlari", "<p>Platformadagi testlar o‘quv va o‘zini tekshirish maqsadida taqdim etiladi.</p>");
//   });
//   document.getElementById("footerPrivacyLink").addEventListener("click", (e) => {
//     e.preventDefault();
//     openModal("Maxfiylik siyosati", "<p>Test natijalaringiz brauzeringizning mahalliy xotirasida (localStorage) saqlanadi.</p>");
//   });

//   renderStats();
//   renderTestCards();
//   renderResults();
// });