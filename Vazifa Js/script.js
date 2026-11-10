const coffeeProducts = [
    {
        id: 1,
        title: "Lungo Coffee",
        desc: "Lorem ipsum dolor, sit amet consectetur adipisicing elit. Sint, debitis.",
        price: "Rs.200",
        image: "https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?auto=format&fit=crop&w=500&q=80"
    },
    {
        id: 2,
        title: "Lungo Coffee",
        desc: "Lorem ipsum dolor, sit amet consectetur adipisicing elit. Sint, debitis.",
        price: "Rs.200",
        image: "https://images.unsplash.com/photo-1509042239860-f550ce710b93?auto=format&fit=crop&w=500&q=80"
    },
    {
        id: 3,
        title: "Lungo Coffee",
        desc: "Lorem ipsum dolor, sit amet consectetur adipisicing elit. Sint, debitis.",
        price: "Rs.200",
        image: "https://images.unsplash.com/photo-1534778101976-62847782c213?auto=format&fit=crop&w=500&q=80"
    },
    {
        id: 4,
        title: "Lungo Coffee",
        desc: "Lorem ipsum dolor, sit amet consectetur adipisicing elit. Sint, debitis.",
        price: "Rs.200",
        image: "https://images.unsplash.com/photo-1572442388796-11668a67e53d?auto=format&fit=crop&w=500&q=80"
    }
];

function renderCards(products, containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;
    
    container.innerHTML = "";

    products.forEach(product => {
        const card = document.createElement("div");
        card.className = "card";
        card.innerHTML = `
            <div class="card-img-container">
                <img src="${product.image}" alt="${product.title}">
                <button class="fav-btn" onclick="toggleFavorite(this)">
                    <i class="fa-regular fa-heart"></i>
                </button>
            </div>
            <div class="card-content">
                <h3 class="card-title">${product.title}</h3>
                <p class="card-desc">${product.desc}</p>
                <div class="card-footer">
                    <span class="price">${product.price}</span>
                    <button class="order-btn" onclick="orderItem('${product.title}')">Oder now</button>
                </div>
            </div>
        `;
        container.appendChild(card);
    });
}

function toggleFavorite(button) {
    const icon = button.querySelector("i");
    if (icon.classList.contains("fa-regular")) {
        icon.classList.remove("fa-regular");
        icon.classList.add("fa-solid");
        button.classList.add("liked");
    } else {
        icon.classList.remove("fa-solid");
        icon.classList.add("fa-regular");
        button.classList.remove("liked");
    }
}

function orderItem(title) {
    alert(`${title} uchun buyurtma qabul qilindi!`);
}

document.addEventListener("DOMContentLoaded", () => {
    renderCards(coffeeProducts, "coffee-grid");
    renderCards(coffeeProducts, "dessert-grid");

    const navItems = document.querySelectorAll(".nav-item");
    navItems.forEach(item => {
        item.addEventListener("click", function(e) {
            e.preventDefault();
            navItems.forEach(nav => nav.classList.remove("active"));
            this.classList.add("active");
        });
    });
});