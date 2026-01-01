import time
import datetime
from notifier import send_notification
def handle_notification(task_name):
    send_notification("Reminder!!", task_name)

def remind_periodically(task_name, hours):
    seconds = hours*3600
    while True:
        handle_notification(task_name)
        time.sleep(seconds)

def remind_at(task_name, reminder_time):
    while True:
        current_time = datetime.datetime.now().strftime("%H:%M")
        if current_time == reminder_time:
            handle_notification(task_name)
            break
        time.sleep(30)
