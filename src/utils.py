"""工具函式模組"""

def format_output(message: str) -> str:
    return f"[GEI-TEST] {message}"

def validate_input(data: dict) -> bool:
    required_fields = ["name", "version"]
    return all(field in data for field in required_fields)
