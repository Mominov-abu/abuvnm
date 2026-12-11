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
});