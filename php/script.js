async function postlar() {
    const response = await fetch("https://jsonplaceholder.typicode.com/posts");
    const posts = await response.json();

    posts.forEach(function (post) {
        const title = document.createElement("h3");
        title.textContent = post.title;
        document.body.append(title);

        const text = document.createElement("p");
        text.textContent = post.body;
        document.body.append(text);
    });
}

postlar();