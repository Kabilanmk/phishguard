
from urllib.parse import urlsplit, parse_qsl
import ipaddress
import tldextract
import math
from collections import Counter


def extract_features(url):

    url = url.strip()

    parsed = urlsplit(url)

    hostname = parsed.hostname or ""
    path = parsed.path
    query = parsed.query

    extractor = tldextract.TLDExtract(suffix_list_urls=())
    domain_info = extractor(hostname)

    # Feature 1
    url_length = len(url)

    # Feature 2
    try:
        ipaddress.ip_address(hostname)
        has_ip_address = 1
    except ValueError:
        has_ip_address = 0

    # Feature 3
    dot_count = url.count(".")

    # Feature 4
    https_flag = 1 if parsed.scheme.lower() == "https" else 0

    # Feature 5
    frequency = Counter(url)
    url_entropy = 0

    if len(url) > 0:
        for count in frequency.values():
            probability = count / len(url)
            url_entropy -= probability * math.log2(probability)

    # Feature 6
    subdomain_count = (
        len(domain_info.subdomain.split("."))
        if domain_info.subdomain else 0
    )

    # Feature 7
    query_param_count = max(
        1,
        len(parse_qsl(query, keep_blank_values=True))
    )

    # Feature 8
    tld_length = len(domain_info.suffix)

    # Feature 9
    path_length = len(path)

    # Feature 10
    has_hyphen_in_domain = 1 if "-" in hostname else 0

    # Feature 11
    number_of_digits = sum(char.isdigit() for char in url)

    # Feature 12
    domain_name_length = len(domain_info.domain)

    # Feature 13
    percentage_numeric_chars = (
        (number_of_digits / len(url)) * 100
        if len(url) > 0 else 0
    )

    features = {
        "url_length": url_length,
        "has_ip_address": has_ip_address,
        "dot_count": dot_count,
        "https_flag": https_flag,
        "url_entropy": url_entropy,
        "subdomain_count": subdomain_count,
        "query_param_count": query_param_count,
        "tld_length": tld_length,
        "path_length": path_length,
        "has_hyphen_in_domain": has_hyphen_in_domain,
        "number_of_digits": number_of_digits,
        "domain_name_length": domain_name_length,
        "percentage_numeric_chars": percentage_numeric_chars
    }

    return features
