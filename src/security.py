"""安全相關工具"""

import hashlib

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def validate_token(token: str) -> bool:
    return len(token) >= 32
