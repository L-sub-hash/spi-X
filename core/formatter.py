import json

def format_for_cli(result: dict) -> str:
    output = f"\n[SCAN TYPE]: {result['type'].upper()}\n[INPUT]: {result['input']}\n"
    output += "-" * 40 + "\n"
    for key, value in result["result"].items():
        output += f"{key.capitalize()}: {value}\n"
    return output

def format_for_html(result: dict) -> dict:
    return result

def format_for_json(result: dict) -> str:
    return json.dumps(result, indent=2)
