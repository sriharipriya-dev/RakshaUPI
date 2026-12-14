
def check_url(url):
    suspicious_words = ["login", "verify", "claim", "prize", "free"]

    if not url.startswith("https://"):
        return "Suspicious URL"

    if "@" in url or len(url) > 75:
        return "Suspicious URL"

    for word in suspicious_words:
        if word in url.lower():
            return "Suspicious URL"

    return "URL looks safe"
