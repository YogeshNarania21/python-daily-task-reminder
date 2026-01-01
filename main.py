from scheduler import remind_periodically, remind_at
import json
import threading

CONFIG_FILE = "config.json"

def load_config():
    with open(CONFIG_FILE, 'r') as file:
        return json.load(file)

def main():
    config = load_config()
    tasks = config.get("reminders",[])

    for task in tasks:
        try:
            if task["type"].lower() == "interval":
                t = threading.Thread(target= remind_periodically, args=(task["name"],task["message"],task["time"]))  
            elif task["type"].lower() == "time":
                t = threading.Thread(target= remind_at, args=(task["name"],task["message"],task["time"]))  
            else:
                print("Invalid task Type configured.")
        except Exception as e:
            print(f"Error while reading the config: {e}")

        t.daemon = True
        t.start()

    while True:
        pass


if __name__ == "__main__":
    main()

