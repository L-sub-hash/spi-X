def scan_domain(domain: str) -> dict:
    # Simulated response — replace with real WHOIS, DNS, subdomain logic
    return {
        "whois": "Registrar: Example Registrar\nCreated: 2000-01-01",
        "dns_records": ["A: 93.184.216.34", "MX: mail.example.com"],
        "subdomains": ["blog.example.com", "shop.example.com"]
    }
