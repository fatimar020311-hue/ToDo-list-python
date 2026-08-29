# 📝 To-Do List Python Program

A simple command-line to-do list program built in Python using Object-Oriented Programming (OOP).

## Features

- ✅ Add tasks with a title and priority level (high/medium/low)
- 📋 View all tasks with their status (done/not done)
- 🥳 Mark tasks as completed
- 🗑️ Delete tasks
- 🔴🟡🟢 Priority shown with color-coded emojis
- Tasks are numbered starting from 1 for a user-friendly experience

## Tech / Concepts Used

- Python OOP (classes, objects, methods)
- `Task` class — represents a single task
- `ToDoList` class — manages a collection of `Task` objects
- Basic error handling with `try/except`
- `enumerate()` for numbered task display

## How to Run

1. Make sure you have Python 3 installed.
2. Clone this repository:
   ```bash
   git clone https://github.com/fatimar020311-hue/todo-list-app.git
   cd todo-list-app
   ```
3. Run the program:
   ```bash
   python todo_list_app.py
   ```

## How to Use

When you run the program, you'll see a menu:

```
1. Add task
2. Show tasks
3. Mark done
4. Delete task
5. Exit
```

- Choose an option by typing its number.
- When adding a task, you'll be asked for a title and a priority level (`high`, `medium`, or `low`).
- When marking a task done or deleting one, the program will show your task list first so you can pick the correct number.

## Example

```
1. Add task
2. Show tasks
3. Mark done
4. Delete task
5. Exit
choose: 1
Enter task title: Learn Python
Enter priority level (high/medium/low): high

choose: 2
1. ❌ Learn Python 🔴 (high)

choose: 3
1. ❌ Learn Python 🔴 (high)
Enter task number to mark done: 1
Marked Done: 🥳 Learn Python 🔴 (high)
```

## Possible Future Improvements

- Save tasks to a file (JSON) so they persist after closing the program
- Edit an existing task's title or priority
- Filter tasks by priority or completion status
- Add due dates

## Author

Built as a beginner Python OOP practice project.

