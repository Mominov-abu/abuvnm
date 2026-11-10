// Baza ma'lumotlari: Shablonlar va UI Komponentlar
const templatesData = [
  {
    id: 1,
    title: "Gourmet Restaurant",
    category: "business",
    type: "free",
    price: 0,
    icon: "fa-utensils",
    desc: "Restoran va kafolar uchun menyu va bron qilish formasi mavjud zamonaviy shablon.",
    code: `<!DOCTYPE html><html><head><style>body{font-family:sans-serif;background:#111;color:#fff;text-align:center;padding:50px;} h1{color:#eab308;} .menu{display:flex;justify-content:center;gap:20px;margin-top:30px;} .item{background:#222;padding:20px;border-radius:8px;}</style></head><body><h1>Gourmet Restaurant</h1><p>Eng masalliqli taomlar faqat bizda!</p><div class="menu"><div class="item"><h3>Steyk</h3><p>$25</p></div><div class="item"><h3>Pizza</h3><p>$15</p></div></div></body></html>`
  },
  {
    id: 2,
    title: "AutoFix — Avtoservis",
    category: "business",
    type: "pro",
    price: 9,
    icon: "fa-car",
    desc: "Xizmatlar katalogi, narxlar jadvali va ariza qoldirish formasi mavjud mukammal landing page.",
    code: `<!DOCTYPE html><html><head><style>body{font-family:sans-serif;background:#0f172a;color:#fff;padding:40px;} h1{color:#38bdf8;} .service{background:#1e293b;padding:15px;margin:10px 0;border-left:4px solid #38bdf8;}</style></head><body><h1>AutoFix Avtoservis</h1><p>Professional ta'mirlash xizmatlari</p><div class="service">Dvigatel diagnostikasi - $30</div><div class="service">Moy almashtirish - $15</div></body></html>`
  },
  {
    id: 3,
    title: "DevPortfolio — Dasturchi Vizitkasi",
    category: "portfolio",
    type: "free",
    price: 0,
    icon: "fa-user-ninja",
    desc: "Frontend dasturchilar uchun loyihalar va ko'nikmalarni namoyish qilish uchun shablon.",
    code: `<!DOCTYPE html><html><head><style>body{font-family:sans-serif;background:#000;color:#00f3ff;padding:50px;text-align:center;} .skills{display:flex;justify-content:center;gap:10px;} span{border:1px solid #00f3ff;padding:5px 10px;border-radius:4px;}</style></head><body><h1>Jon Doe - Fullstack Dev</h1><p>Men zamonaviy veb-saytlar yarataman</p><div class="skills"><span>HTML</span><span>CSS</span><span>JS</span></div></body></html>`
  },
  {
    id: 4,
    title: "TechShop — E-Commerce Store",
    category: "e-commerce",
    type: "pro",
    price: 15,
    icon: "fa-cart-shopping",
    desc: "Gadjetlar va texnika vositalarini sotishga mo'ljallangan interaktiv onlayn do'kon.",
    code: `<!DOCTYPE html><html><head><style>body{font-family:sans-serif;background:#f8fafc;color:#0f172a;padding:40px;} .grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;} .card{background:#fff;padding:20px;box-shadow:0 2px 8px rgba(0,0,0,0.1);border-radius:8px;} button{background:#22c55e;color:#fff;border:none;padding:8px 15px;border-radius:4px;cursor:pointer;}</style></head><body><h1>TechShop Store</h1><div class="grid"><div class="card"><h3>Wireless Headphones</h3><p>$99</p><button>Sotib olish</button></div></div></body></html>`
  }
];

const componentsData = [
  {
    id: 1,
    title: "Neon Hover Button",
    previewHtml: `<button class="neon-btn">Buyurtma berish</button>`,
    code: `<button class="neon-btn">Buyurtma berish</button>\n\n/* CSS */\n.neon-btn {\n  padding: 12px 28px;\n  color: #00f3ff;\n  border: 2px solid #00f3ff;\n  background: transparent;\n  font-weight: bold;\n  border-radius: 8px;\n  cursor: pointer;\n  transition: 0.3s;\n}\n.neon-btn:hover {\n  background: #00f3ff;\n  color: #000;\n  box-shadow: 0 0 15px #00f3ff;\n}`
  },
  {
    id: 2,
    title: "Glassmorphism Card",
    previewHtml: `<div class="glass-card"><h3>Glass Card</h3><p>Zamonaviy Shaffof Dizayn</p></div>`,
    code: `<div class="glass-card">\n  <h3>Glass Card</h3>\n  <p>Zamonaviy Shaffof Dizayn</p>\n</div>\n\n/* CSS */\n.glass-card {\n  background: rgba(255, 255, 255, 0.05);\n  backdrop-filter: blur(10px);\n  border: 1px solid rgba(255, 255, 255, 0.1);\n  padding: 15px 25px;\n  border-radius: 10px;\n  text-align: center;\n}`
  }
];

// Tizim holati (State)
let isProUser = localStorage.getItem('isProUser') === 'true';
let downloadedFiles = JSON.parse(localStorage.getItem('downloadedFiles')) || [];
let activePayItem = null;

// Sahifa yuklanganda render qilish
document.addEventListener('DOMContentLoaded', () => {
  renderTemplates('all');
  renderComponents();
  updateUserBadge();
});

// User Maqomini Yangilash
function updateUserBadge() {
  const badge = document.getElementById('user-badge');
  if (isProUser) {
    badge.innerText = "PRO Account";
    badge.style.background = "#eab308";
    badge.style.color = "#000";
    badge.style.fontWeight = "bold";
  }
}

// Shablonlarni Render Qilish
function renderTemplates(category) {
  const container = document.getElementById('templates-container');
  container.innerHTML = '';

  const filtered = category === 'all' 
    ? templatesData 
    : templatesData.filter(t => t.category === category);

  filtered.forEach(item => {
    const isOwner = isProUser || item.type === 'free' || downloadedFiles.includes(item.id);
    
    const card = document.createElement('div');
    card.className = 'template-card';
    card.innerHTML = `
      <div class="badge ${item.type}">${item.type === 'free' ? 'BEPUL' : 'PRO ($' + item.price + ')'}</div>
      <div class="template-img-placeholder"><i class="fa-solid ${item.icon}"></i></div>
      <div class="template-info">
        <h3>${item.title}</h3>
        <p>${item.desc}</p>
        <div class="template-actions">
          <button class="btn-demo" onclick="openLiveDemo(${item.id})">Live Demo</button>
          ${isOwner 
            ? `<button class="btn-download" onclick="downloadFile(${item.id})">Yuklash</button>`
            : `<button class="btn-buy" onclick="initiatePayment(${item.id})">Sotib olish</button>`
          }
        </div>
      </div>
    `;
    container.appendChild(card);
  });
}

// Komponentlarni Render Qilish
function renderComponents() {
  const container = document.getElementById('components-container');
  container.innerHTML = '';

  componentsData.forEach(item => {
    const card = document.createElement('div');
    card.className = 'card';
    card.innerHTML = `
      <h3>${item.title}</h3>
      <div class="preview-box">${item.previewHtml}</div>
      <div class="code-box"><code>${escapeHtml(item.code)}</code></div>
      <button class="btn-secondary" onclick="copyToClipboard(\`${escapeJsQuotes(item.code)}\`)">
        <i class="fa-regular fa-copy"></i> Kodni nusxalash
      </button>
    `;
    container.appendChild(card);
  });
}

// Live Demo Modali
function openLiveDemo(id) {
  const item = templatesData.find(t => t.id === id);
  document.getElementById('demo-title').innerText = item.title + " (Live Demo)";
  
  const container = document.getElementById('demo-container');
  container.innerHTML = `<iframe id="demo-frame" class="demo-frame" srcdoc="${escapeHtml(item.code)}"></iframe>`;
  
  openModal('modal-demo');
}

function setDevice(device) {
  const frame = document.getElementById('demo-frame');
  if (frame) {
    if (device === 'mobile') {
      frame.classList.add('mobile');
    } else {
      frame.classList.remove('mobile');
    }
  }
}

// To'lov Jarayoni
function initiatePayment(id) {
  const item = templatesData.find(t => t.id === id);
  activePayItem = item;
  document.getElementById('pay-item-name').innerText = item.title;
  document.getElementById('pay-item-price').innerText = '$' + item.price;
  openModal('modal-pay');
}

function processPayment(e) {
  e.preventDefault();
  if (!activePayItem) return;

  // Simulyatsiya xarid
  downloadedFiles.push(activePayItem.id);
  localStorage.setItem('downloadedFiles', JSON.stringify(downloadedFiles));
  
  closeModal('modal-pay');
  showToast("To'lov muvaffaqiyatli o'tdi! Fayl yuklanmoqda...");
  
  downloadFile(activePayItem.id);
  renderTemplates('all');
}

function buyProSubscription() {
  isProUser = true;
  localStorage.setItem('isProUser', 'true');
  updateUserBadge();
  showToast("Tabriklaymiz! PRO Obuna faollashtirildi.");
  renderTemplates('all');
}

// Faylni Yuklab Olish (HTML file generator)
function downloadFile(id) {
  const item = templatesData.find(t => t.id === id);
  const blob = new Blob([item.code], { type: 'text/html' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `${item.title.toLowerCase().replace(/\s+/g, '-')}.html`;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
  showToast("Fayl muvaffaqiyatli yuklab olindi!");
}

// Yuklangan fayllar modali
function renderMyDownloads() {
  const listContainer = document.getElementById('my-files-list');
  listContainer.innerHTML = '';

  if (downloadedFiles.length === 0 && !isProUser) {
    listContainer.innerHTML = `<p style="color:#94a3b8;">Sizda hali yuklab olingan pullik fayllar yo'q.</p>`;
  } else {
    templatesData.forEach(item => {
      if (item.type === 'free' || downloadedFiles.includes(item.id) || isProUser) {
        const row = document.createElement('div');
        row.style.cssText = "display:flex; justify-between; align-items:center; background:#0f172a; padding:10px; margin-bottom:10px; border-radius:6px;";
        row.innerHTML = `
          <span><i class="fa-solid ${item.icon}"></i> ${item.title}</span>
          <button class="btn-download" onclick="downloadFile(${item.id})">Qayta Yuklash</button>
        `;
        listContainer.appendChild(row);
      }
    });
  }
  openModal('modal-my-files');
}

// Qidiruv va Filtrlash
function filterCategory(cat, btn) {
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  renderTemplates(cat);
}

function filterItems() {
  const query = document.getElementById('search-input').value.toLowerCase();
  const templateCards = document.querySelectorAll('.template-card');
  
  templateCards.forEach(card => {
    const title = card.querySelector('h3').innerText.toLowerCase();
    if (title.includes(query)) {
      card.style.display = 'flex';
    } else {
      card.style.display = 'none';
    }
  });
}

// Utility funksiyalar
function copyToClipboard(text) {
  navigator.clipboard.writeText(text).then(() => {
    showToast("Kod nusxalandi!");
  });
}

function showToast(msg) {
  const toast = document.getElementById('toast');
  toast.innerText = msg;
  toast.style.display = 'block';
  setTimeout(() => {
    toast.style.display = 'none';
  }, 3000);
}

function openModal(id) {
  document.getElementById(id).style.display = 'flex';
}

function closeModal(id) {
  document.getElementById(id).style.display = 'none';
}

function escapeHtml(str) {
  return str.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

function escapeJsQuotes(str) {
  return str.replace(/`/g, '\\`').replace(/\$/g, '\\$');
}