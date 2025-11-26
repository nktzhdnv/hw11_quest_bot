import json
import os

FILE = "users.json"
users = {}


def load_users():
    global users
    if os.path.exists(FILE):
        try:
            with open(FILE, "r", encoding="utf-8") as file:
                data = json.load(file)
                users.clear()
                users.update(data)
        except:
            users.clear()
    else:
        users.clear()



def save_users():
    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(users, file, ensure_ascii=False, indent=4)
