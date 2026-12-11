document.addEventListener("DOMContentLoaded", function () {
  const TESTS = [
    {
      id: "math",
      subject: "Matematika",
      topic: "Algebra va geometriya",
      level: "O‘rta daraja",
      description: "Tenglamalar, ildizlar va yuzani hisoblash bo‘yicha test.",
      questionsCount: 10,
      minutes: 15
    },
    {
      id: "physics",
      subject: "Fizika",
      topic: "Mexanika va elektr",
      level: "O‘rta daraja",
      description: "Kuch, tezlik, Om qonuni va elektr birliklari bo‘yicha test.",
      questionsCount: 10,
      minutes: 15
    },
    {
      id: "uzbek",
      subject: "Ona tili",
      topic: "Grammatika va imlo",
      level: "Boshlang‘ich",
      description: "To‘g‘ri yozish va so‘z turkumlarini aniqlash bo‘yicha test.",
      questionsCount: 10,
      minutes: 15
    },
    {
      id: "english",
      subject: "Ingliz tili",
      topic: "Grammar & Vocabulary",
      level: "O‘rta daraja",
      description: "Zamonlar, artikllar va so‘z boyligi bo‘yicha test.",
      questionsCount: 10,
      minutes: 15
    }
  ];

  const cardsGrid = document.getElementById("testCardsGrid");

  cardsGrid.innerHTML = TESTS.map(function (test) {
    return `
      <div class="test-card">
        <div>
          <h3>${test.subject}</h3>
          <p><strong>${test.topic}</strong> · ${test.level}</p>
          <p>${test.description}</p>
        </div>
        <div>
          <p>${test.questionsCount} ta savol · ${test.minutes} daqiqa</p>
          <button type="button" class="start-btn">Boshlash</button>
        </div>
      </div>
    `;
  }).join("");

  // Profil va kirish oynasi
  const profileBtn = document.getElementById("profileBtn");
  const openLoginBtn = document.getElementById("openLoginBtn");
  const logoutBtn = document.getElementById("logoutBtn");

  const loginModal = document.getElementById("loginModal");
  const closeLoginBtn = document.getElementById("closeLoginBtn");
  const loginForm = document.getElementById("loginForm");
  const loginName = document.getElementById("loginName");
  const loginEmail = document.getElementById("loginEmail");

  const profileModal = document.getElementById("profileModal");
  const closeProfileBtn = document.getElementById("closeProfileBtn");
  const profileInfoBox = document.getElementById("profileInfoBox");

  function renderProfile() {
    const name = localStorage.getItem("student_name");
    if (name) {
      profileBtn.textContent = name;
      openLoginBtn.hidden = true;
      logoutBtn.hidden = false;
    } else {
      profileBtn.textContent = "Mehmon";
      openLoginBtn.hidden = false;
      logoutBtn.hidden = true;
    }
  }

  openLoginBtn.addEventListener("click", function () {
    loginModal.hidden = false;
  });

  closeLoginBtn.addEventListener("click", function () {
    loginModal.hidden = true;
  });

  loginModal.addEventListener("click", function (e) {
    if (e.target === loginModal) {
      loginModal.hidden = true;
    }
  });

  loginForm.addEventListener("submit", function (e) {
    e.preventDefault();
    const name = loginName.value.trim();
    const email = loginEmail.value.trim();
    if (!name) return;

    localStorage.setItem("student_name", name);
    localStorage.setItem("student_email", email);
    loginForm.reset();
    loginModal.hidden = true;
    renderProfile();
  });

  logoutBtn.addEventListener("click", function () {
    localStorage.removeItem("student_name");
    localStorage.removeItem("student_email");
    renderProfile();
  });

  profileBtn.addEventListener("click", function () {
    const name = localStorage.getItem("student_name");
    const email = localStorage.getItem("student_email");

    if (name) {
      profileInfoBox.innerHTML = `
        <p><strong>Holat:</strong> Kirilgan</p>
        <p><strong>Ism:</strong> ${name}</p>
        <p><strong>Email:</strong> ${email || "Kiritilmagan"}</p>
      `;
    } else {
      profileInfoBox.innerHTML = `
        <p>Siz hozir <strong>Mehmon</strong> sifatida kirgansiz.</p>
        <p>Profilga kirish uchun yuqoridagi <strong>Kirish</strong> tugmasini bosing.</p>
      `;
    }

    profileModal.hidden = false;
  });

  closeProfileBtn.addEventListener("click", function () {
    profileModal.hidden = true;
  });

  profileModal.addEventListener("click", function (e) {
    if (e.target === profileModal) {
      profileModal.hidden = true;
    }
  });

  renderProfile();
});