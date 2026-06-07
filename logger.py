from datetime import datetime

def log_message(role, message):
    with open("agent.log", "a", encoding="utf-8") as f:
        f.write(
            f"\n[{datetime.now()}] {role}: {message}\n"
        )