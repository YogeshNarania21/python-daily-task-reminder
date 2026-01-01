from scheduler import remind_periodically, remind_at
def main():
    print("*****Daily Task Reminder*****")
    task_name = input("Enter the task name: ")

    task_type = input("Enter 1 for periodic notification \n" \
    "Enter 2 for reminder at specific time.\n")

    if task_type == '1':
        hours = input("After how many hours reminder should be sent? ")
        remind_periodically(task_name, hours)
    elif task_type == '2':
        time = input("Enter the time (HH:MM in 24 hour format)")
        remind_at(task_name,time)
    else:
        print("Invalid selection !!!")


if __name__ == "__main__":
    main()

