# 📝 Python To-Do List Application

A simple command-line To-Do List application built using Python. This program allows users to manage daily tasks by adding, viewing, removing, and marking tasks as completed.

## 🚀 Features

- Add new tasks
- View all tasks
- Remove tasks from the list
- Mark tasks as completed
- Interactive menu-driven interface
- Stores task status (Pending / Completed)

## 📂 Project Structure

```
todo_list.py
README.md
```

## 🛠️ Requirements

- Python 3.x

No external libraries are required.

## ▶️ How to Run

1. Save the Python code in a file named:

```bash
todo_list.py
```

2. Open a terminal or command prompt.

3. Navigate to the project directory:

```bash
cd path/to/project
```

4. Run the program:

```bash
python todo_list.py
```

## 📋 Menu Options

When the program starts, the following menu will be displayed:

```text
*** Main Menu ***
1. Add a new task
2. View tasks
3. Remove a task
4. Mark a task as completed
5. Exit
```

### 1. Add a New Task
Enter a task name and it will be added to the To-Do List with a default status of **Pending**.

### 2. View Tasks
Displays all tasks along with their current status.

Example:

```text
1: Complete Python Assignment - pending
2: Buy Groceries - completed
```

### 3. Remove a Task
Enter the task index to delete a task from the list.

### 4. Mark a Task as Completed
Enter the task index to change its status from **Pending** to **Completed**.

### 5. Exit
Closes the application.

## 💻 Example Usage

```text
*** Main Menu ***
1. Add a new task
2. View tasks
3. Remove a task
4. Mark a task as completed
5. Exit

Enter your choice: 1
Enter a task: Learn Python
New Task added successfully

Enter your choice: 2

Your Todo List:
1: Learn Python - pending

Enter your choice: 4
Enter the index of the task to mark as completed: 1
Task Learn Python has completed

Enter your choice: 2

Your Todo List:
1: Learn Python - completed
```

## 🔮 Future Improvements

- Save tasks to a file (JSON or TXT)
- Load tasks automatically when the application starts
- Add task priorities
- Add due dates
- Search tasks
- Edit existing tasks
- GUI version using Tkinter

## 👨‍💻 Author

Created as a beginner Python project to practice:

- Lists
- Dictionaries
- Functions
- Loops
- Conditional Statements
- User Input Handling

## 📜 License

This project is open-source and free to use for learning and educational purposes.
