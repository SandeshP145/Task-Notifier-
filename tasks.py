import time
from datetime import datetime

from plyer import notification

task = []



def time_1():
    time_of_message = input("Enter the time the notification appears (24 Hour Format, E.g., 14:30): ")
    hours, minutes = time_of_message.split(":")
    hours = int(hours)
    minutes = int(minutes)
    hour_current = datetime.now().hour
    minute_current = datetime.now().minute
    time_to_wait = (hours - hour_current) * 3600 + (minutes - minute_current) * 60

    return time_to_wait
def task_list():
    while True:
        tasks = input("Enter your tasks for today: (Enter 'done' to finish) ")
        if tasks == "done" or tasks == "Done":
            return
        task.append(tasks)


task_list()




time.sleep(time_1())
notification.notify(
    title="To do list: ",
    message= '\n'.join(task), # How many seconds before popup appears
    timeout= 30  # how many seconds the popup stays
)

