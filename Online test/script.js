// ================================
// TESTIFY ONLINE TEST PLATFORM
// ================================

// MA'LUMOTLAR
const STORAGE_KEY = "testify_data_v1";

let data = JSON.parse(localStorage.getItem(STORAGE_KEY)) || {
    tests: [],
    questions: [],
    users: [],
    results: [],
    settings: {
        platformName: "Testify",
        adminName: "Admin"
    }
};

let currentTest = null;
let currentQuestionIndex = 0;
let selectedAnswers = {};
let timerInterval = null;
let timeLeft = 0;


// ================================
// SAVE DATA
// ================================

function saveData() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
    renderAll();
}


// ================================
// ESCAPE HTML
// ================================

function escapeHTML(value) {
    return String(value ?? "")
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}


// ================================
// DATE
// ================================

document.getElementById("currentDate").textContent =
    new Date().toLocaleDateString("uz-UZ", {
        year: "numeric",
        month: "long",
        day: "numeric"
    });


// ================================
// NAVIGATION
// ================================

const navButtons = document.querySelectorAll(".nav-btn[data-page]");

navButtons.forEach(button => {
    button.addEventListener("click", () => {
        showPage(button.dataset.page);

        document.getElementById("sidebar").classList.remove("open");
    });
});


function showPage(pageName) {

    document.querySelectorAll(".page").forEach(page => {
        page.classList.remove("active");
    });

    const page = document.getElementById(pageName);

    if (!page) return;

    page.classList.add("active");

    navButtons.forEach(button => {
        button.classList.toggle(
            "active",
            button.dataset.page === pageName
        );
    });

    const titles = {
        dashboard: "Dashboard",
        tests: "Tests",
        questions: "Questions",
        users: "Users",
        results: "Results",
        settings: "Settings",
        quiz: "Test topshirish",
        quizResult: "Test natijasi"
    };

    document.getElementById("pageTitle").textContent =
        titles[pageName] || pageName;
}


// MOBILE MENU

document.getElementById("menuToggle").addEventListener("click", () => {
    document.getElementById("sidebar").classList.toggle("open");
});


// ================================
// TOAST
// ================================

function toast(message) {

    const element = document.getElementById("toast");

    element.textContent = message;
    element.classList.add("show");

    setTimeout(() => {
        element.classList.remove("show");
    }, 2500);
}


// ================================
// MODALS
// ================================

function openModal(id) {
    document.getElementById(id).classList.add("show");
}

function closeModal(id) {
    document.getElementById(id).classList.remove("show");
}

document.querySelectorAll(".modal").forEach(modal => {

    modal.addEventListener("click", event => {

        if (event.target === modal) {
            modal.classList.remove("show");
        }

    });

});


// ================================
// CREATE TEST
// ================================

function openTestModal(testId = null) {

    const form = document.getElementById("testForm");

    form.reset();

    document.getElementById("testId").value = "";

    if (testId) {

        const test = data.tests.find(t => t.id === testId);

        if (!test) return;

        document.getElementById("testId").value = test.id;
        document.getElementById("testName").value = test.name;
        document.getElementById("testCategory").value = test.category;
        document.getElementById("testDuration").value = test.duration;
        document.getElementById("testDescription").value = test.description;

    }

    openModal("testModal");
}


document.getElementById("testForm").addEventListener("submit", event => {

    event.preventDefault();

    const id = document.getElementById("testId").value;

    const testData = {
        name: document.getElementById("testName").value.trim(),
        category: document.getElementById("testCategory").value.trim(),
        duration: Number(document.getElementById("testDuration").value),
        description: document.getElementById("testDescription").value.trim()
    };

    if (!testData.name || !testData.category) {
        toast("Barcha kerakli maydonlarni to'ldiring!");
        return;
    }

    if (id) {

        const test = data.tests.find(t => t.id === id);

        if (test) {
            Object.assign(test, testData);
        }

        toast("Test yangilandi!");

    } else {

        data.tests.push({
            id: crypto.randomUUID(),
            ...testData,
            createdAt: new Date().toISOString()
        });

        toast("Yangi test yaratildi!");

    }

    closeModal("testModal");

    saveData();

});


// ================================
// DELETE TEST
// ================================

function deleteTest(id) {

    if (!confirm("Ushbu testni o'chirmoqchimisiz?")) {
        return;
    }

    data.tests = data.tests.filter(test => test.id !== id);

    data.questions = data.questions.filter(
        question => question.testId !== id
    );

    saveData();

    toast("Test o'chirildi!");

}


// ================================
// RENDER TESTS
// ================================

function renderTests() {

    const container = document.getElementById("testsList");

    const search = (
        document.getElementById("testSearch").value || ""
    ).toLowerCase();

    const tests = data.tests.filter(test => {

        return (
            test.name.toLowerCase().includes(search) ||
            test.category.toLowerCase().includes(search)
        );

    });

    if (tests.length === 0) {

        container.innerHTML = `
            <div class="empty-state">
                Testlar mavjud emas.
            </div>
        `;

        return;
    }

    container.innerHTML = `
        <div class="table-wrap">
            <table>

                <thead>
                    <tr>
                        <th>Test nomi</th>
                        <th>Kategoriya</th>
                        <th>Savollar</th>
                        <th>Vaqt</th>
                        <th>Amallar</th>
                    </tr>
                </thead>

                <tbody>

                    ${tests.map(test => {

                        const questionCount = data.questions.filter(
                            q => q.testId === test.id
                        ).length;

                        return `
                            <tr>

                                <td>
                                    <strong>${escapeHTML(test.name)}</strong>
                                </td>

                                <td>${escapeHTML(test.category)}</td>

                                <td>${questionCount}</td>

                                <td>${test.duration} min</td>

                                <td>
                                    <div class="action-buttons">

                                        <button
                                            class="small-btn edit-btn"
                                            onclick="openTestModal('${test.id}')">
                                            Edit
                                        </button>

                                        <button
                                            class="small-btn delete-btn"
                                            onclick="deleteTest('${test.id}')">
                                            Delete
                                        </button>

                                        <button
                                            class="small-btn"
                                            style="background:#e8f8ef;color:#16a673"
                                            onclick="startTest('${test.id}')">
                                            Start
                                        </button>

                                    </div>
                                </td>

                            </tr>
                        `;

                    }).join("")}

                </tbody>

            </table>
        </div>
    `;

}


// ================================
// CREATE QUESTION
// ================================

function openQuestionModal(questionId = null) {

    const form = document.getElementById("questionForm");

    form.reset();

    document.getElementById("questionId").value = "";

    updateTestSelect();

    if (data.tests.length === 0) {

        toast("Avval test yaratishingiz kerak!");

        return;
    }

    if (questionId) {

        const question = data.questions.find(
            q => q.id === questionId
        );

        if (!question) return;

        document.getElementById("questionId").value = question.id;

        document.getElementById("questionTest").value =
            question.testId;

        document.getElementById("questionTextInput").value =
            question.text;

        question.options.forEach((option, index) => {

            document.getElementById("option" + index).value =
                option;

        });

        document.getElementById("correctOption").value =
            question.correctAnswer;

    }

    openModal("questionModal");
}


function updateTestSelect() {

    const select = document.getElementById("questionTest");

    select.innerHTML = data.tests.map(test => {

        return `
            <option value="${test.id}">
                ${escapeHTML(test.name)}
            </option>
        `;

    }).join("");

}


document.getElementById("questionForm").addEventListener("submit", event => {

    event.preventDefault();

    const id = document.getElementById("questionId").value;

    const questionData = {

        testId: document.getElementById("questionTest").value,

        text: document.getElementById("questionTextInput").value.trim(),

        options: [
            document.getElementById("option0").value.trim(),
            document.getElementById("option1").value.trim(),
            document.getElementById("option2").value.trim(),
            document.getElementById("option3").value.trim()
        ],

        correctAnswer: Number(
            document.getElementById("correctOption").value
        )

    };

    if (
        !questionData.text ||
        questionData.options.some(option => !option)
    ) {

        toast("Savol va barcha variantlarni to'ldiring!");

        return;

    }

    if (id) {

        const question = data.questions.find(q => q.id === id);

        if (question) {
            Object.assign(question, questionData);
        }

        toast("Savol yangilandi!");

    } else {

        data.questions.push({
            id: crypto.randomUUID(),
            ...questionData
        });

        toast("Savol yaratildi!");

    }

    closeModal("questionModal");

    saveData();

});


// ================================
// DELETE QUESTION
// ================================

function deleteQuestion(id) {

    if (!confirm("Savolni o'chirmoqchimisiz?")) {
        return;
    }

    data.questions = data.questions.filter(
        question => question.id !== id
    );

    saveData();

    toast("Savol o'chirildi!");

}


// ================================
// RENDER QUESTIONS
// ================================

function renderQuestions() {

    const container = document.getElementById("questionsList");

    const search = (
        document.getElementById("questionSearch").value || ""
    ).toLowerCase();

    const questions = data.questions.filter(question => {

        const test = data.tests.find(
            t => t.id === question.testId
        );

        return (
            question.text.toLowerCase().includes(search) ||
            (test && test.name.toLowerCase().includes(search))
        );

    });

    if (questions.length === 0) {

        container.innerHTML = `
            <div class="empty-state">
                Savollar mavjud emas.
            </div>
        `;

        return;
    }

    container.innerHTML = `
        <div class="table-wrap">
            <table>

                <thead>
                    <tr>
                        <th>Savol</th>
                        <th>Test</th>
                        <th>Variantlar</th>
                        <th>Amallar</th>
                    </tr>
                </thead>

                <tbody>

                    ${questions.map(question => {

                        const test = data.tests.find(
                            t => t.id === question.testId
                        );

                        return `
                            <tr>

                                <td>
                                    ${escapeHTML(question.text)}
                                </td>

                                <td>
                                    ${escapeHTML(test?.name || "Test topilmadi")}
                                </td>

                                <td>
                                    ${question.options.length} ta
                                </td>

                                <td>

                                    <div class="action-buttons">

                                        <button
                                            class="small-btn edit-btn"
                                            onclick="openQuestionModal('${question.id}')">
                                            Edit
                                        </button>

                                        <button
                                            class="small-btn delete-btn"
                                            onclick="deleteQuestion('${question.id}')">
                                            Delete
                                        </button>

                                    </div>

                                </td>

                            </tr>
                        `;

                    }).join("")}

                </tbody>

            </table>
        </div>
    `;

}


// ================================
// USERS
// ================================

function openUserModal() {

    document.getElementById("userForm").reset();

    openModal("userModal");

}


document.getElementById("userForm").addEventListener("submit", event => {

    event.preventDefault();

    const name = document.getElementById("userName").value.trim();

    const email = document.getElementById("userEmail").value.trim();

    const emailExists = data.users.some(
        user => user.email.toLowerCase() === email.toLowerCase()
    );

    if (emailExists) {

        toast("Bu email oldin qo'shilgan!");

        return;

    }

    data.users.push({

        id: crypto.randomUUID(),

        name,

        email,

        status: "Active",

        createdAt: new Date().toISOString()

    });

    closeModal("userModal");

    saveData();

    toast("User qo'shildi!");

});


function toggleUser(id) {

    const user = data.users.find(
        u => u.id === id
    );

    if (!user) return;

    user.status = user.status === "Active" ? "Blocked" : "Active";

    saveData();

}


function deleteUser(id) {

    if (!confirm("Userni o'chirmoqchimisiz?")) {
        return;
    }

    data.users = data.users.filter(
        user => user.id !== id
    );

    saveData();

    toast("User o'chirildi!");

}


function renderUsers() {

    const container = document.getElementById("usersList");

    const search = (
        document.getElementById("userSearch").value || ""
    ).toLowerCase();

    const users = data.users.filter(user => {

        return (
            user.name.toLowerCase().includes(search) ||
            user.email.toLowerCase().includes(search)
        );

    });

    if (users.length === 0) {

        container.innerHTML = `
            <div class="empty-state">
                Foydalanuvchilar mavjud emas.
            </div>
        `;

        return;

    }

    container.innerHTML = `
        <div class="table-wrap">
            <table>

                <thead>
                    <tr>
                        <th>Ism</th>
                        <th>Email</th>
                        <th>Status</th>
                        <th>Amallar</th>
                    </tr>
                </thead>

                <tbody>

                    ${users.map(user => `

                        <tr>

                            <td>
                                <strong>${escapeHTML(user.name)}</strong>
                            </td>

                            <td>${escapeHTML(user.email)}</td>

                            <td>

                                <span class="status ${
                                    user.status === "Blocked" ? "blocked" : ""
                                }">

                                    ${user.status}

                                </span>

                            </td>

                            <td>

                                <div class="action-buttons">

                                    <button
                                        class="small-btn edit-btn"
                                        onclick="toggleUser('${user.id}')">

                                        ${user.status === "Active" ? "Block" : "Activate"}

                                    </button>

                                    <button
                                        class="small-btn delete-btn"
                                        onclick="deleteUser('${user.id}')">

                                        Delete

                                    </button>

                                </div>

                            </td>

                        </tr>

                    `).join("")}

                </tbody>

            </table>
        </div>
    `;

}


// ================================
// START TEST
// ================================

function startTest(testId) {

    const test = data.tests.find(
        t => t.id === testId
    );

    if (!test) {

        toast("Test topilmadi!");

        return;

    }

    const questions = data.questions.filter(
        q => q.testId === testId
    );

    if (questions.length === 0) {

        toast("Bu testda hali savollar yo'q!");

        return;

    }

    currentTest = test;

    currentTest.questions = questions;

    currentQuestionIndex = 0;

    selectedAnswers = {};

    timeLeft = test.duration * 60;

    document.getElementById("quizTitle").textContent = test.name;

    document.getElementById("quizSubtitle").textContent =
        questions.length + " ta savol";

    showPage("quiz");

    renderQuizQuestion();

    startTimer();

}


// ================================
// TIMER
// ================================

function startTimer() {

    clearInterval(timerInterval);

    updateTimerDisplay();

    timerInterval = setInterval(() => {

        timeLeft--;

        updateTimerDisplay();

        if (timeLeft <= 0) {

            clearInterval(timerInterval);

            finishTest();

        }

    }, 1000);

}


function updateTimerDisplay() {

    const minutes = Math.floor(timeLeft / 60);

    const seconds = timeLeft % 60;

    document.getElementById("timer").textContent =

        String(minutes).padStart(2, "0") +

        ":" +

        String(seconds).padStart(2, "0");

}


// ================================
// RENDER QUIZ QUESTION
// ================================

function renderQuizQuestion() {

    const question = currentTest.questions[currentQuestionIndex];

    const total = currentTest.questions.length;

    document.getElementById("questionNumber").textContent =
        `Savol ${currentQuestionIndex + 1} / ${total}`;

    document.getElementById("questionText").textContent =
        question.text;

    document.getElementById("progressBar").style.width =
        ((currentQuestionIndex + 1) / total * 100) + "%";

    document.getElementById("answeredCount").textContent =
        Object.keys(selectedAnswers).length + " ta javob";

    const optionsContainer = document.getElementById("options");

    optionsContainer.innerHTML = question.options.map((option, index) => {

        const selected = selectedAnswers[question.id] === index;

        return `

            <div
                class="option ${selected ? "selected" : ""}"
                onclick="selectAnswer(${index})">

                <div class="option-letter">

                    ${String.fromCharCode(65 + index)}

                </div>

                <span>${escapeHTML(option)}</span>

            </div>

        `;

    }).join("");

    document.getElementById("prevQuestion").disabled =
        currentQuestionIndex === 0;

    document.getElementById("nextQuestion").textContent =
        currentQuestionIndex === total - 1
        ? "Testni tugatish"
        : "Keyingi →";

}


// ================================
// SELECT ANSWER
// ================================

function selectAnswer(index) {

    const question = currentTest.questions[currentQuestionIndex];

    selectedAnswers[question.id] = index;

    renderQuizQuestion();

}


// ================================
// NEXT QUESTION
// ================================

document.getElementById("nextQuestion").addEventListener("click", () => {

    const total = currentTest.questions.length;

    if (currentQuestionIndex === total - 1) {

        finishTest();

        return;

    }

    currentQuestionIndex++;

    renderQuizQuestion();

});


document.getElementById("prevQuestion").addEventListener("click", () => {

    if (currentQuestionIndex > 0) {

        currentQuestionIndex--;

        renderQuizQuestion();

    }

});


// ================================
// FINISH TEST
// ================================

function finishTest() {

    clearInterval(timerInterval);

    const questions = currentTest.questions;

    let correct = 0;

    questions.forEach(question => {

        if (
            selectedAnswers[question.id] === question.correctAnswer
        ) {

            correct++;

        }

    });

    const total = questions.length;

    const wrong = total - correct;

    const percent = Math.round(correct / total * 100);

    const result = {

        id: crypto.randomUUID(),

        testId: currentTest.id,

        testName: currentTest.name,

        userName: "Demo User",

        correct,

        wrong,

        total,

        percent,

        date: new Date().toISOString()

    };

    data.results.push(result);

    saveData();

    document.getElementById("resultTestName").textContent =
        currentTest.name;

    document.getElementById("resultPercent").textContent =
        percent + "%";

    document.getElementById("correctAnswers").textContent =
        correct;

    document.getElementById("wrongAnswers").textContent =
        wrong;

    document.getElementById("totalAnswers").textContent =
        total;

    showPage("quizResult");

}


// ================================
// RESULTS
// ================================

function renderResults() {

    const container = document.getElementById("resultsList");

    if (data.results.length === 0) {

        container.innerHTML = `
            <div class="empty-state">
                Hali test natijalari mavjud emas.
            </div>
        `;

        return;

    }

    container.innerHTML = `

        <div class="table-wrap">

            <table>

                <thead>
                    <tr>
                        <th>Test</th>
                        <th>User</th>
                        <th>To'g'ri</th>
                        <th>Noto'g'ri</th>
                        <th>Foiz</th>
                        <th>Sana</th>
                        <th>Amal</th>
                    </tr>
                </thead>

                <tbody>

                    ${data.results.slice().reverse().map(result => `

                        <tr>

                            <td>${escapeHTML(result.testName)}</td>

                            <td>${escapeHTML(result.userName)}</td>

                            <td>${result.correct}</td>

                            <td>${result.wrong}</td>

                            <td>
                                <strong>${result.percent}%</strong>
                            </td>

                            <td>
                                ${new Date(result.date).toLocaleDateString("uz-UZ")}
                            </td>

                            <td>

                                <button
                                    class="small-btn delete-btn"
                                    onclick="deleteResult('${result.id}')">

                                    Delete

                                </button>

                            </td>

                        </tr>

                    `).join("")}

                </tbody>

            </table>

        </div>

    `;

}


function deleteResult(id) {

    if (!confirm("Natijani o'chirmoqchimisiz?")) {
        return;
    }

    data.results = data.results.filter(
        result => result.id !== id
    );

    saveData();

}


// ================================
// DASHBOARD
// ================================

function renderDashboard() {

    document.getElementById("statTests").textContent =
        data.tests.length;

    document.getElementById("statQuestions").textContent =
        data.questions.length;

    document.getElementById("statUsers").textContent =
        data.users.length;

    document.getElementById("statResults").textContent =
        data.results.length;


    const testsContainer = document.getElementById("dashboardTests");

    if (data.tests.length === 0) {

        testsContainer.innerHTML = `
            <div class="empty-state">
                Hali test yaratilmagan.
            </div>
        `;

    } else {

        testsContainer.innerHTML = data.tests.slice(0, 5).map(test => {

            const count = data.questions.filter(
                q => q.testId === test.id
            ).length;

            return `

                <div class="test-item">

                    <div>

                        <h4>${escapeHTML(test.name)}</h4>

                        <p>
                            ${escapeHTML(test.category)}
                            • ${count} ta savol
                            • ${test.duration} min
                        </p>

                    </div>

                    <button
                        class="small-btn edit-btn"
                        onclick="startTest('${test.id}')">

                        Start

                    </button>

                </div>

            `;

        }).join("");

    }


    const resultContainer = document.getElementById("dashboardResults");

    const recentResults = data.results.slice(-5).reverse();

    if (recentResults.length === 0) {

        resultContainer.innerHTML = `
            <div class="empty-state">
                Natijalar mavjud emas.
            </div>
        `;

    } else {

        resultContainer.innerHTML = recentResults.map(result => `

            <div class="test-item">

                <div>

                    <h4>${escapeHTML(result.testName)}</h4>

                    <p>
                        ${result.correct}/${result.total} to'g'ri javob
                    </p>

                </div>

                <strong style="color:var(--primary)">
                    ${result.percent}%
                </strong>

            </div>

        `).join("");

    }

}


// ================================
// SETTINGS
// ================================

function saveSettings() {

    data.settings.platformName =
        document.getElementById("platformName").value;

    data.settings.adminName =
        document.getElementById("adminName").value;

    saveData();

    toast("Sozlamalar saqlandi!");

}


function resetData() {

    if (!confirm("Barcha ma'lumotlar o'chadi. Davom etasizmi?")) {
        return;
    }

    localStorage.removeItem(STORAGE_KEY);

    location.reload();

}


// ================================
// RENDER ALL
// ================================

function renderAll() {

    renderDashboard();

    renderTests();

    renderQuestions();

    renderUsers();

    renderResults();

}


// ================================
// INITIALIZATION
// ================================

document.getElementById("platformName").value =
    data.settings.platformName || "Testify";

document.getElementById("adminName").value =
    data.settings.adminName || "Admin";

renderAll();

showPage("dashboard");