import time
import datetime
from notifier import send_notification
def handle_notification(task_name, message):
    send_notification( task_name, message)

def remind_periodically(task_name, message, hours):
    print(f"Started reminder for: {task_name}")
    seconds = int(hours)*3600
    while True:
        handle_notification(task_name, message)
        time.sleep(seconds)

def remind_at(task_name,message, reminder_time):
    print(f"Started reminder for: {task_name}")
    while True:
        current_time = datetime.datetime.now().strftime("%H:%M")
        if current_time == reminder_time:
            handle_notification(task_name, message)
            break
        time.sleep(30)
