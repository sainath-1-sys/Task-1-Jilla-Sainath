#create an empty list to store the tasks and their status
todo_list=[]


# Function to add a task to the todo list
def add_task():
    task=input("Enter a task: ")
    todo_list.append({"task":task,"status":"pending"})
    print("New Task added successfully\n")




# Function to view all tasks in the todo list
def view_tasks():
    print("Your Todo List:")
    if len(todo_list)==0:
        print("No pending tasks,you can enjoy your day")
    else:
        for index,task in enumerate(todo_list,1):
            print(f"{index}: {task['task']} - {task['status']}")
            print("\n")

# Function to remove a task
def remove_task():
    if len(todo_list)==0:
        print("List is empty!")
    else:
        search_index=int(input("Enter the index of the task to remove: ")) - 1
        if 0 <= search_index < len(todo_list):
            removed_task= todo_list.pop(search_index)
            print(f"Task Rremoved :{removed_task}")
        else:
            print("Invalid index, please try again")

#Function to mark a task as completed
def mark_completed():
    if len(todo_list)==0:
        print("List is empty!")
    else:
        search_index=int(input("Enter the index of the task to mark as completed: ")) - 1
        if 0 <= search_index < len(todo_list):
           todo_list[search_index]["status"]="completed"
           print(f"Task {todo_list[search_index]['task']} has completed")
        else:
            print("Invalid index, please try again")






def menu():
    while(True):
        print("*** Main Menu ***")
        print("1. Add a new task")
        print("2.view tasks")
        print("3.Remove a task")
        print("4.Marks a task as completed")
        print("5.Exit")

        choice=input("Enter your choice: ")
        if choice=="1":
            add_task()
        elif choice=="2":
            view_tasks()
        elif choice=="3":
            remove_task()
        elif choice=="4":
            mark_completed()
        elif choice=="5":
            print("Exiting the application, Thank you ")
            exit()
        else:
            print("invalid choice, please try again")
menu()    