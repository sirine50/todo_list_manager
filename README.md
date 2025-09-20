📝 To-Do List Manager (with Alarm Notifications)

A simple command-line To-Do List Manager built in Python.
It allows you to add, view, and delete tasks with due dates — and even plays an alarm sound when a task is due!

🚀 Features

Add tasks with a title and due date/time.

Automatically save & load tasks from a todo.json file.

Shows next upcoming task and warns about overdue tasks.

Real-time alarm system 🔔 (using a background thread).

Simple command-line interface for managing tasks.

▶️ Usage

Run the script:

python to_Do_list_manager.py


Then follow the on-screen menu:

Click 1 to Add task
Click 2 to View task
Click 3 to Delete a task
Click 4 to Exit

🔔 Alarm Feature

The program runs a background thread that checks every 5 seconds.

When the current time matches a task’s due date, you’ll hear a beep sound (on Windows) and see a notification in the console.

📌 Notes

todo.json is ignored by Git (so your personal tasks won’t get uploaded).

Works best on Windows because of winsound. On Linux/Mac, you’d need to replace it with another sound library.

💡 Future Improvements

Add editing tasks instead of only delete/re-add.

GUI or web interface.

Cross-platform notification system.