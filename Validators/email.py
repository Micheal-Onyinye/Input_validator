import re
from utils.patterns import EMAIL_REGAX


def email_validator(email: str) -> (bool, str):

  if not email:
    return False, "Email is required."

  if len(email) >= 254:
    return False, "Email must be less than 254 characters."

  if not re.match(EMAIL_REGAX, email):
    return False, "Invalid email format."

  return True, "Valid email."


