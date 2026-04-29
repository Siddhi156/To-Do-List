#create a to do list with functions to Add, delete, view tasks and Mark tasks as completed
from datetime import datetime

# Create an empty list to store tasks
tasks = []

# Function to add a task with priority and due date
def add_task(task, priority="Medium", due_date=None):
    tasks.append({"task": task, "completed": False, "priority": priority, "due_date": due_date})

# Function to delete a task
def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)

# Function to view tasks
def view_tasks():
    if not tasks:
        print("No tasks yet.")
    else:
        current_date = datetime.now().date()
        for i, task in enumerate(tasks):
            status = "✓" if task["completed"] else "✗"
            priority = task.get("priority", "Medium")
            due = task.get("due_date", "No due date")
            # Color code priority
            priority_symbol = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}.get(priority, "🟡")
            
            # Check for overdue tasks
            overdue_warning = ""
            if due and due != "No due date":
                try:
                    task_due = datetime.strptime(due, "%Y-%m-%d").date()
                    if task_due < current_date and not task["completed"]:
                        overdue_warning = " ⚠️ OVERDUE!"
                except:
                    pass
            
            print(f"{i}. [{status}] {task['task']} | Priority: {priority_symbol} {priority} | Due: {due}{overdue_warning}")

# Function to mark a task as completed
def mark_completed(index):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True

# Main function to run the to-do list application
def main():
    while True:
        print("\nTo-Do List:")
        view_tasks()
        print("\nOptions:")
        print("1. Add Task")
        print("2. Delete Task")
        print("3. Mark Task as Completed")
        print("4. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            task = input("Enter a new task: ")
            print("Priority levels: 1. High  2. Medium  3. Low")
            priority_choice = input("Choose priority (1/2/3) or press Enter for Medium: ")
            priority_map = {"1": "High", "2": "Medium", "3": "Low"}
            priority = priority_map.get(priority_choice, "Medium")
            due_date = input("Enter due date (YYYY-MM-DD) or press Enter to skip: ").strip()
            if not due_date:
                due_date = None
            add_task(task, priority, due_date)
        elif choice == "2":
            index = int(input("Enter the index of the task to delete: "))
            delete_task(index)
        elif choice == "3":
            index = int(input("Enter the index of the task to mark as completed: "))
            mark_completed(index)
        elif choice == "4":
            print("Exiting the to-do list application.")
            break
        else:
            print("Invalid option. Please try again.")
if __name__ == "__main__":    
    
    main()

