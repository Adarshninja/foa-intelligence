def validate_schema(data):
    required_fields = [
        "foa_id", "title", "agency", "description", "source_url"
    ]

    for field in required_fields:
        if field not in data:
            raise ValueError(f"Missing field: {field}")

    return True