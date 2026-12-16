
// Get HTML elements
const taskForm = document.getElementById("taskForm");
const taskTitle = document.getElementById("taskTitle");
const taskDescription = document.getElementById("taskDescription");
const taskList = document.getElementById("taskList");

const totalTasks = document.getElementById("totalTasks");
const pendingTasks = document.getElementById("pendingTasks");
const completedTasks = document.getElementById("completedTasks");

// Temporary in-memory task storage
let tasks = [];
let nextId = 1;

// Create a new task
taskForm.addEventListener("submit", function(event) {
    event.preventDefault();

    const title = taskTitle.value.trim();
    const description = taskDescription.value.trim();

    if (title === "") {
        alert("Please enter a task title.");
        return;
    }

    const newTask = {
        id: nextId++,
        title: title,
        description: description,
        status: "pending"
    };

    tasks.push(newTask);

    taskForm.reset();

    displayTasks();
});

// Display all tasks
function displayTasks() {

    taskList.innerHTML = "";

    if (tasks.length === 0) {
        taskList.innerHTML = `
            <p class="empty-message">
                No tasks yet. Add your first task!
            </p>
        `;
    }

    tasks.forEach(function(task) {

        const taskCard = document.createElement("div");

        taskCard.className = "task-card";

        if (task.status === "completed") {
            taskCard.classList.add("completed");
        }

        const title = document.createElement("h3");
        title.textContent = task.title;

        const description = document.createElement("p");
        description.textContent = task.description || "No description provided.";

        const status = document.createElement("span");
        status.className = "status";
        status.textContent = task.status;

        const actions = document.createElement("div");
        actions.className = "task-actions";

        const completeButton = document.createElement("button");
        completeButton.className = "complete-btn";
        completeButton.textContent =
            task.status === "completed" ? "Undo" : "Complete";

        completeButton.addEventListener("click", function() {
            toggleTask(task.id);
        });

        const editButton = document.createElement("button");
        editButton.className = "edit-btn";
        editButton.textContent = "Edit";

        editButton.addEventListener("click", function() {
            editTask(task.id);
        });

        const deleteButton = document.createElement("button");
        deleteButton.className = "delete-btn";
        deleteButton.textContent = "Delete";

        deleteButton.addEventListener("click", function() {
            deleteTask(task.id);
        });

        actions.appendChild(completeButton);
        actions.appendChild(editButton);
        actions.appendChild(deleteButton);

        taskCard.appendChild(title);
        taskCard.appendChild(description);
        taskCard.appendChild(status);
        taskCard.appendChild(actions);

        taskList.appendChild(taskCard);

    });

    updateStatistics();
}

// Update task statistics
function updateStatistics() {

    const total = tasks.length;

    const completed = tasks.filter(function(task) {
        return task.status === "completed";
    }).length;

    const pending = total - completed;

    totalTasks.textContent = total;
    pendingTasks.textContent = pending;
    completedTasks.textContent = completed;
}

// Mark task as completed or pending
function toggleTask(id) {

    tasks = tasks.map(function(task) {

        if (task.id === id) {

            return {
                ...task,
                status: task.status === "completed"
                    ? "pending"
                    : "completed"
            };

        }

        return task;

    });

    displayTasks();
}

// Edit task
function editTask(id) {

    const task = tasks.find(function(task) {
        return task.id === id;
    });

    if (!task) return;

    const updatedTitle = prompt("Enter updated task title:", task.title);

    if (updatedTitle === null) return;

    if (updatedTitle.trim() === "") {
        alert("Task title cannot be empty.");
        return;
    }

    const updatedDescription = prompt(
        "Enter updated description:",
        task.description
    );

    if (updatedDescription === null) return;

    task.title = updatedTitle.trim();
    task.description = updatedDescription.trim();

    displayTasks();
}

// Delete task
function deleteTask(id) {

    const confirmDelete = confirm(
        "Are you sure you want to delete this task?"
    );

    if (!confirmDelete) return;

    tasks = tasks.filter(function(task) {
        return task.id !== id;
    });

    displayTasks();
}

// Initial display
displayTasks();
