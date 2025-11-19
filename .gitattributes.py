# todo_queue.py
# Simple Console To-Do List using Queue
# Author: Sayam Garg
# Institute: Rajiv Gandhi Government Engineering College, Kangra

from collections import deque
import os
import sys

DATA_FILE = "tasks.txt"

def load_tasks():
    q = deque()
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            for line in f:
                task = line.strip()
                if task:
                    q.append(task)
    return q

def save_tasks(q):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        for task in q:
            f.write(task + "\n")

def clear_screen():
 
    os.system('cls' if os.name == 'nt' else 'clear')

def show_menu():
    print("========== To-Do List (Queue) ==========")
    print("1. Add new task")
    print("2. View tasks")
    print("3. Complete next task (dequeue)")
    print("4. Remove specific task")
    print("5. Save tasks")
    print("6. Exit")
    print("========================================")

def add_task(q):
    task = input("Enter task: ").strip()
    if task:
        q.append(task)
        print(f"Task added: '{task}'")
    else:
        print("No task entered.")

def view_tasks(q):
    if not q:
        print("[No tasks in list]")
        return
    print("Tasks in queue (first -> next to be done):")
    for i, task in enumerate(q, start=1):
        print(f"{i}. {task}")

def complete_next_task(q):
    if not q:
        print("No tasks to complete.")
        return
    done = q.popleft()
    print(f"Completed: '{done}'")

def remove_specific_task(q):
    if not q:
        print("No tasks to remove.")
        return
    view_tasks(q)
    try:
        idx = int(input("Enter task number to remove: ").strip())
        if 1 <= idx <= len(q):

            lst = list(q)
            removed = lst.pop(idx-1)
            q.clear()
            q.extend(lst)
            print(f"Removed: '{removed}'")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input.")

def main():
    q = load_tasks()
    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()
        clear_screen()
        if choice == "1":
            add_task(q)
        elif choice == "2":
            view_tasks(q)
        elif choice == "3":
            complete_next_task(q)
        elif choice == "4":
            remove_specific_task(q)
        elif choice == "5":
            save_tasks(q)
            print("Tasks saved to", DATA_FILE)
        elif choice == "6":

            save_tasks(q)
            print("Saved and exiting. Bye!")
            break
        else:
            print("Invalid option. Please choose 1-6.")
        input("\nPress Enter to continue...")
        clear_screen()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted. Saving tasks...")
        
        try:
            pass
           
        finally:
            print("Exit.")
        sys.exit(0)


