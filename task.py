tasks = []

def add_task(task):
    tasks.remove(task)
    print("Task added successfully!")

add_task("Complete Python assignment")
add_task("Study Git and GitHub")


print("Task List:", tasks)