import re

class RegexEngine:
    """
    Jury 1: Rule-based engine for phishing detection using regular expressions.
    detects common patterns in phishing messages, such as URLs, phone numbers, and suspicious keywords.
    """

    def __init__(self) -> None:
        
        # TLDS
        self.suspicious_tlds = r"\.(xyz|biz|info|io|tr|ru|site|top|online|pw)\b"
        # URL Shorteners
        self.url_shorteners = r"(bit\.ly|t\.co|cutt\.ly|tinyurl\.com|goo\.gl|ow\.ly|is\.gd|buff\.ly|adf\.ly|bitly\.com)"
        # IP Addresses
        self.ip_links = r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"
        # Suspicious Keywords
        self.urgent_keywords = r"\b(icra|ceza|hukuk|dosya|bloke|iptal|acil|kazan|çekiliş|idari|gizli)\w*"

    def predict_proba(self,text):
        """Predicts the probability of a message being phishing based on regex patterns."""
        score = 0
        text = text.lower()

        # Apply rules and calculate score
        if re.search(self.url_shorteners, text):
            score += 0.7
        if re.search(self.suspicious_tlds, text):
            score += 0.8
        if re.search(self.ip_links, text):
            score += 0.7
        if re.search(self.urgent_keywords, text):
            score += 0.3
        
        return min(score, 1.0)
    