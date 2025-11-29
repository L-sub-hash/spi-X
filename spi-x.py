from core.dispatcher import dispatch_scan
from core.formatter import format_for_cli

if __name__ == "__main__":
    user_input = input("Enter target (email, IP, domain, username): ")
    result = dispatch_scan(user_input)
    print(format_for_cli(result))
