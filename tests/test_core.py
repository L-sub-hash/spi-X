from core.parser import detect_input_type

def test_detect_email():
    assert detect_input_type("test@example.com") == "email"

def test_detect_ip():
    assert detect_input_type("8.8.8.8") == "ip"

def test_detect_domain():
    assert detect_input_type("example.com") == "domain"

def test_detect_username():
    assert detect_input_type("subhash007") == "username"
