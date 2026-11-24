// async function postlar() {
//     const response = await fetch("https://jsonplaceholder.typicode.com/posts");
//     const posts = await response.json();

//     posts.forEach(function (post) {
//         const title = document.createElement("h3");
//         title.textContent = post.title;
//         document.body.append(title);

//         const text = document.createElement("p");
//         text.textContent = post.body;
//         document.body.append(text);
//     });
// }

// postlar();




async function rasmlar() {
    const response = await fetch("https://jsonplaceholder.typicode.com/photos");
    const photos = await response.json();

    const fragment = document.createDocumentFragment();

    photos.forEach(function (photo) {
        const title = document.createElement("h4");
        title.textContent = photo.title;

        const img = document.createElement("img");
        img.src = photo.thumbnailUrl;
        img.alt = photo.title;
        img.loading = "lazy";

        fragment.append(title, img);
    });
    document.body.append(fragment);
}

rasmlar();









// async function albomlar() {
//     const response = await fetch("https://jsonplaceholder.typicode.com/albums");
//     const albums = await response.json();

//     const fragment = document.createDocumentFragment();

//     albums.forEach(function (album) {
//         const card = document.createElement("div");

//         const title = document.createElement("h4");
//         title.textContent = `${album.id}. ${album.title}`;

//         const info = document.createElement("p");
//         info.textContent = `Foydalanuvchi ID: ${album.userId}`;

//         card.append(title, info);
//         fragment.append(card);
//     });

//     document.body.append(fragment);
// }

// albomlar();