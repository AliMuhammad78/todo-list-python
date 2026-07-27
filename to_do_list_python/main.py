while True:
    print("---------- TO DO LIST ----------")
    print("1. Add a Task")
    print("2. View Tasks")
    print("3. Mark Task as Complete")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. Exit")


    def open_tasks():
        try:
            f = open("tasks.txt", "r")
            tasks = f.readlines()
            f.close()
        except FileNotFoundError:
            tasks = []
        return tasks



    def add_task():
        try:
            tasks = open_tasks()
            task = input("Enter the task: ")
            if task in tasks:
                print("Task already exists.")
                return
            with open("tasks.txt", "a") as f:           
                
                f.write(task  + "\n")
                print("Task added successfully.")
                print(f"An error occurred while adding the task: {e}")
    
        except Exception as e:
            print(f"An error occurred while adding the task: {e}")



    def view_tasks():
        tasks = open_tasks()
        print("Your Tasks:")
        if not tasks:
            print("No tasks found.")
        else:
            for i , task in enumerate(tasks):
                print(f"{i+1} . {task.strip()}")
        
        print(f"Total number of  tasks: {len(tasks)}")




    def mark_task_complete():
        tasks = open_tasks()
        print("Your Tasks : ")
        if not tasks:
            print("No tasks found.")
        else:
            for i , task in enumerate(tasks):
                print(f"{i+1} . {task.strip()}")
        try: 
            task_num = int(input("Enter the task number to mark as complete: "))
            if task_num < 1 or task_num > len(tasks):
                print("Invalid task number.")
                return
        except ValueError:
            print("Invalid input. Please enter a valid task number.")
            
        for i , task in enumerate(tasks):
            if i == task_num -1:
                if " - Completed" in tasks[i]:
                    print("Task is already completed.")
                else:
                    tasks[i] = task.strip() + " - Completed\n"
                    print(f"Task {task_num} marked as complete.") 
                    break  
        with open("tasks.txt", "w") as f:
                    f.writelines(tasks)
            



    def delete_task():
        tasks = open_tasks()
        print("Your Tasks : ")
        if not tasks:
            print("No tasks found.")
        else:
            for i , task in enumerate(tasks):
                print(f"{i+1} . {task.strip()}")

        try:
            task_num = int(input("Enter the task number to delete: "))
        except ValueError:
            print("Invalid input. Please enter a valid task number.")
            
        for i , task in enumerate(tasks):
            if i == task_num -1:
                tasks.pop(i)
                with open("tasks.txt", "w") as f:
                    f.writelines(tasks)
                print(f"Task {task_num} deleted successfully.")
                break
    
    def search_task():
        tasks = open_tasks()
        search_query = input("Enter the keyword for task to search: ")
        found_tasks = [task for task in tasks if search_query.lower() in task.lower()]
        if found_tasks:
            print("Search Results:")
            for task in found_tasks:
                print(f" - {task.strip()}")
        else:
            print("No matching tasks found.")

    try:
        choice = int(input("Enter your choice (1-6): "))
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 5.")
        exit()

    if choice == 1 :
        add_task()

    elif choice == 2 : 
       view_tasks()

    elif choice == 3 :
        mark_task_complete()
    
    elif choice == 4 :
        delete_task()
    
    elif choice == 5 :
        search_task()

    elif choice == 6 :
        print("Exiting the program.")
        exit()

    else:
        print("Invalid choice. Please enter a number between 1 and 6.")

