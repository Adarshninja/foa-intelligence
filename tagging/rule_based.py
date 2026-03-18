RULES = {
    "AI": ["machine learning", "artificial intelligence", "deep learning", "neural network"],
    "Healthcare": ["health", "medical", "hospital"],
    "Climate": ["climate", "environment", "sustainability"],
    "Education": ["education", "learning", "students"]
}

def apply_rules(text):
    text = text.lower()
    tags = []

    for tag, keywords in RULES.items():
        if any(keyword in text for keyword in keywords):
            tags.append(tag)

    return tags