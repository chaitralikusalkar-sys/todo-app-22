const API = "http://127.0.0.1:8000";

// LOAD TASKS
window.onload = loadTasks;

async function loadTasks() {
    const res = await fetch(`${API}/tasks`);
    const tasks = await res.json();

    const taskList = document.getElementById("taskList");
    taskList.innerHTML = "";

    tasks.forEach(task => {
        taskList.innerHTML += `
        <div class="task">
            <h3>${task.title}</h3>
            <p>${task.description}</p>
            <p>Status: ${task.completed ? "Completed" : "Pending"}</p>

            <button onclick="updateTask(${task.id})">Update</button>
            <button onclick="completeTask(${task.id})">Complete</button>
            <button onclick="deleteTask(${task.id})">Delete</button>
        </div>
        `;
    });
}


// ADD TASK (POST JSON)
async function addTask() {
    const title = document.getElementById("title").value;
    const description = document.getElementById("description").value;

    await fetch(`${API}/tasks`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ title, description })
    });

    document.getElementById("title").value = "";
    document.getElementById("description").value = "";

    loadTasks();
}
//Update task
async function updateTask(id) {
    const newTitle = document.getElementById("updateTitle").value;
    const newDescription = document.getElementById("updateDesc").value;

    await fetch(`${API}/tasks/${id}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            title: newTitle,
            description: newDescription
        })
    });

    loadTasks();
}



// MARK COMPLETE (PATCH)
async function completeTask(id) {
    await fetch(`${API}/tasks/${id}`, {
        method: "PATCH"
    });

    loadTasks();
}


// DELETE TASK
async function deleteTask(id) {
    await fetch(`${API}/tasks/${id}`, {
        method: "DELETE"
    });

    loadTasks();
}