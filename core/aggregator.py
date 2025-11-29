from core.dispatcher import dispatch_scan

def batch_scan(inputs: list) -> list:
    results = []
    for item in inputs:
        result = dispatch_scan(item)
        results.append(result)
    return results
