from core.dispatcher import dispatch_scan
from core.formatter import format_for_html
from modules.utils import log_event, save_report

def process_scan(input_value: str) -> dict:
    log_event(f"Scan started for input: {input_value}")
    result = dispatch_scan(input_value)
    save_report(result)
    log_event(f"Scan completed. Type: {result['type']}")
    return format_for_html(result)
