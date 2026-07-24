// 示例JavaScript代码 - 包含常见问题

function login(username, password) {
    // SQL注入风险
    const query = `SELECT * FROM users WHERE username='${username}' AND password='${password}'`;
    executeQuery(query);
}

// 全局变量污染
let config = {
    apiKey: 'sk-secret-key',
    endpoint: 'https://api.example.com'
};

// 缺少错误处理
function fetchUserData(userId) {
    fetch(`/api/users/${userId}`)
        .then(res => res.json())
        .then(data => {
            console.log(data.name);
        });
}

// 回调地狱
function loadData(callback) {
    fetch('/api/data')
        .then(res => res.json())
        .then(data => {
            fetch(`/api/details/${data.id}`)
                .then(res => res.json())
                .then(details => {
                    fetch(`/api/comments/${details.postId}`)
                        .then(res => res.json())
                        .then(comments => {
                            callback({ data, details, comments });
                        });
                });
        });
}

// 性能问题：重复DOM操作
function renderList(items) {
    const container = document.getElementById('list');
    items.forEach(item => {
        const div = document.createElement('div');
        div.innerHTML = `<span>${item.name}</span>`;
        container.appendChild(div);
    });
}
