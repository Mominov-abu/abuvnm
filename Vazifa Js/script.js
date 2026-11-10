const coffeeProducts = [
    {
        id: 1,
        title: "Lungo Coffee",
        desc: "Lorem ipsum dolor, sit amet consectetur adipisicing elit. Sint, debitis.",
        price: 200,
        currency: "Rs.",
        image: "https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?auto=format&fit=crop&w=500&q=80"
    },
    {
        id: 2,
        title: "Lungo Coffee",
        desc: "Lorem ipsum dolor, sit amet consectetur adipisicing elit. Sint, debitis.",
        price: 200,
        currency: "Rs.",
        image: "https://images.unsplash.com/photo-1509042239860-f550ce710b93?auto=format&fit=crop&w=500&q=80"
    },
    {
        id: 3,
        title: "Lungo Coffee",
        desc: "Lorem ipsum dolor, sit amet consectetur adipisicing elit. Sint, debitis.",
        price: 200,
        currency: "Rs.",
        image: "https://images.unsplash.com/photo-1534778101976-62847782c213?auto=format&fit=crop&w=500&q=80"
    },
    {
        id: 4,
        title: "Lungo Coffee",
        desc: "Lorem ipsum dolor, sit amet consectetur adipisicing elit. Sint, debitis.",
        price: 200,
        currency: "Rs.",
        image: "https://images.unsplash.com/photo-1572442388796-11668a67e53d?auto=format&fit=crop&w=500&q=80"
    }
];

let selectedItem = null;
let currentQuantity = 1;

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
                    <span class="price">${product.currency}${product.price}</span>
                    <button class="order-btn" onclick="openOrderModal(${product.id})">Oder now</button>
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

function openOrderModal(productId) {
    selectedItem = coffeeProducts.find(p => p.id === productId);
    if (!selectedItem) return;

    currentQuantity = 1;
    updateModalView();

    document.getElementById("order-modal").classList.add("active");
}

function updateModalView() {
    document.getElementById("modal-item-title").innerText = selectedItem.title;
    document.getElementById("modal-item-img").src = selectedItem.image;
    document.getElementById("item-qty").innerText = currentQuantity;

    const totalPrice = selectedItem.price * currentQuantity;
    document.getElementById("modal-item-price").innerText = `${selectedItem.currency}${totalPrice}`;
}

function closeModal() {
    document.getElementById("order-modal").classList.remove("active");
    selectedItem = null;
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

    document.getElementById("increase-qty").addEventListener("click", () => {
        currentQuantity++;
        updateModalView();
    });

    document.getElementById("decrease-qty").addEventListener("click", () => {
        if (currentQuantity > 1) {
            currentQuantity--;
            updateModalView();
        }
    });

    document.getElementById("confirm-order-btn").addEventListener("click", () => {
        const totalPrice = selectedItem.price * currentQuantity;
        alert(`Harid amalga oshirildi!\n\nMahsulot: ${selectedItem.title}\nSoni: ${currentQuantity} ta\nJami summa: ${selectedItem.currency}${totalPrice}`);
        closeModal();
    });

    document.getElementById("cancel-order-btn").addEventListener("click", () => {
        alert("Buyurtma bekor qilindi.");
        closeModal();
    });
});