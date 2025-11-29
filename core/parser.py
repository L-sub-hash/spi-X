import re

def detect_input_type(user_input: str) -> str:
    if re.match(r"[^@]+@[^@]+\.[^@]+", user_input):
        return "email"
    elif re.match(r"^\d{1,3}(\.\d{1,3}){3}$", user_input):
        return "ip"
    elif re.match(r"^[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$", user_input):
        return "domain"
    elif re.match(r"^[a-zA-Z0-9_]{3,}$", user_input):
        return "username"
    else:
        return "unknown"
