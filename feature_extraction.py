from urllib.parse import urlparse
import ipaddress


def extract_features(url):
    parsed_url = urlparse(url)

    domain = parsed_url.netloc
    domain = domain.split("@")[-1]

    try:
        ipaddress.ip_address(domain.split(":")[0])
        is_domain_ip = 1
    except ValueError:
        is_domain_ip = 0

    domain_parts = domain.split(".")
    no_of_subdomain = max(0, len(domain_parts) - 2)

    return {
        "URLLength": len(url),
        "DomainLength": len(domain),
        "IsDomainIP": is_domain_ip,
        "NoOfSubDomain": no_of_subdomain,
        "HasObfuscation": int("@" in url or "%" in url),
        "NoOfObfuscatedChar": url.count("%"),
        "NoOfEqualsInURL": url.count("="),
        "NoOfQMarkInURL": url.count("?"),
        "NoOfAmpersandInURL": url.count("&"),
        "IsHTTPS": int(parsed_url.scheme.lower() == "https")
    }