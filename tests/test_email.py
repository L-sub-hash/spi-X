from modules.email import scan_email

def test_scan_email():
    result = scan_email("test@example.com")
    assert "breaches" in result
