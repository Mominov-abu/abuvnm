async function postlar(){
    const data = fetch()
    posts = await data.json()

    posts.forEach(function(post, key){
        const title = document.createElement('h3')
        title.textContent = post.title
        document.body.append(title)

        const text = document.createElement('p')
        text.textContent = post.body
        document.body.append(text)
    })
}