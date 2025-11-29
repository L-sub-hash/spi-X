from core.parser import detect_input_type
from modules import email, ip, domain, username

def dispatch_scan(user_input: str) -> dict:
    input_type = detect_input_type(user_input)

    if input_type == "email":
        result = email.scan_email(user_input)
    elif input_type == "ip":
        result = ip.scan_ip(user_input)
    elif input_type == "domain":
        result = domain.scan_domain(user_input)
    elif input_type == "username":
        result = username.scan_username(user_input)
    else:
        result = {"error": "Unsupported input type."}

    return {
        "input": user_input,
        "type": input_type,
        "result": result
    }
