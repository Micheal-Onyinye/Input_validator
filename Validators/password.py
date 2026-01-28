import re
from utils.patterns import MIN_PASSWORD_LENGTH,PASSWORD_CHARSETS, PASSWORD_HAS_UPPERCASE, PASSWORD_HAS_LOWERCASE, PASSWORD_HAS_DIGIT, PASSWORD_HAS_SPECIAL 

def password_validator(password: str) -> (bool, str):
  if not password:
    return False, "Password is required."

  if len(password) < MIN_PASSWORD_LENGTH:
    return False, f"Password must be at least {MIN_PASSWORD_LENGTH} characters long."

  if not PASSWORD_HAS_UPPERCASE.search(password):
    return False, "Password must contain at least one uppercase letter."

  if not PASSWORD_HAS_LOWERCASE.search(password):
    return False, "Password must contain at least one lowercase letter."

  if not PASSWORD_HAS_DIGIT.search(password):
    return False, "Password must contain at least one digit."

  if not PASSWORD_HAS_SPECIAL.search(password):
    return False, "Password must contain at least one special character."

  return True, "Valid password."

