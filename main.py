import datetime

def log(action):
    with open("system.log","a") as f:
        f.write(f"{datetime.datetime.now()} - {action}\n")
    print("Log registrado:", action)

log("User login")
log("User created task")