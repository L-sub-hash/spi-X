from modules.ip import scan_ip

def test_scan_ip():
    result = scan_ip("8.8.8.8")
    assert "geolocation" in result
