from datetime import datetime
import threading
import time
import winsound
import json
import os


def check_date(date_to_check):
    pattern = "%Y-%m-%d %H:%M"
    try:
        datetime.strptime(date_to_check, pattern)
        return True
    except ValueError:
        return False    

if os.path.exists("todo.json"):
    with open("todo.json", "r") as file:
        tasks = json.load(file)
else:        
    os.path.join(os.getcwd(), "todo.json")
    tasks = []
    with open("todo.json", 'w') as file:
        json.dump(tasks, file, indent=4)


def alarm_check():
    while True:
        for task in tasks:
            date = datetime.strptime(task["date"], '%Y-%m-%d %H:%M')
            date_now = datetime.now().replace(second=0, microsecond=0)
            if date <= date_now and not task['notified']:
                # Task is due and not yet notified
                winsound.Beep(1000, 1000)   # Alarm sound
                print(f"🔔 Task due: {task['task']} | {task['date']}")
                task['notified'] = True 
            if date > date_now:
                task['notified'] = False
        time.sleep(5)


def show_status():
    dates = [task["date"] for task in tasks if datetime.strptime(task["date"], '%Y-%m-%d %H:%M') > datetime.now()]
    overdue_tasks =[task for task in tasks if datetime.strptime(task["date"], '%Y-%m-%d %H:%M') <= datetime.now()] 
    dates.sort()
    if dates:
        for i ,task in enumerate(tasks):
            if task['date'] == dates[0]:
                index = i
        print(f"🔔 Next Task: {tasks[index]['task']} | due {tasks[index]['date']}") 

    if overdue_tasks:
        for task in overdue_tasks:
            print(f"🚨 Task MISSED: {task['task']} {task['date']}")
    
    else:
        print("No upcoming tasks!")


t = threading.Thread(target=alarm_check, daemon=True)
t.start()

while True:
    
    show_status()

    print("Click 1 to Add task")
    print("Click 2 to View task")
    print("Click 3 to delete a task")
    print("click 4 to Exit")

    try:
        choice = int(input("Enter you choice: "))
        if choice not in [1, 2, 3, 4]:
            raise ValueError
    except ValueError:
        print("You shoud enter 1, 2, 3 or 4")    
        continue

    if choice == 1:
        print("                 ADD TASK")
        print("Enter the task")
        task = input("Task: ")
        date = input("Enter the due date (year-month-day hour:min): ")
        if task and check_date(date):
            tasks.insert(0, {
                "task": task.title(),
                "date": date,
                "notified": False
            })
            with open("todo.json", 'w') as file:
                json.dump(tasks, file, indent=4) 
        else:
            print("You need to enter something and the date needs to be in the right pattern")    
    elif choice == 2:
        print("                 VIEW TASK")
        if tasks:
            for i, task in enumerate(tasks):
                print(f"{i + 1}. {task['task']} | due: {task['date']}")
            print(f"There is currently {len(tasks)} {'tasks' if len(tasks) > 1 else 'task'}")
        else:
            print("No tasks yet!!")    

    elif choice == 3:
        print("                 DELETE TASK")
        delete_all = input("Do you want to delete all the tasks [yes/no]: ").lower()
        if delete_all == 'yes':
            tasks.clear()
            print("All of the tasks has been deleted")
            continue

        if tasks:
            nums = [i + 1 for i in range(len(tasks))]
            for i, task in enumerate(tasks):
                print(f"{i + 1}.{task['task']} | due: {task['date']}")
            
            try:
                chosen_num = int(input("Enter the number of the task you want delete: "))
                if chosen_num not in nums:
                    raise ValueError
                else:
                    task =tasks[chosen_num - 1]['task']
                    tasks.remove(tasks[chosen_num - 1])      
                    print(f"Task: {task} has been deleted")
            except ValueError:
                print("The chosen number needs to be an integer and one of the number shown")
        with open("todo.json", 'w') as file:
             json.dump(tasks, file, indent=4)         
    else:
        break 

with open("todo.json", 'w') as file:
    json.dump(tasks, file, indent=4) 
print("Goodbye! Your tasks have been saved.")          