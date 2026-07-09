"""
Short Code Generation Utilities.
Provides cryptographically secure random string generation for URL shortening.
"""
import secrets
import string

# Professional touch: Removed ambiguous characters (0, O, I, l, 1) to prevent user confusion
SAFE_CHARACTERS = string.ascii_uppercase + string.digits
AMBIGUOUS_CHARACTERS = {'0', 'O', 'I', '1', 'L'}
SAFE_CHARACTERS = ''.join(c for c in SAFE_CHARACTERS if c not in AMBIGUOUS_CHARACTERS)

def generate_short_code(length: int = 6) -> str:
    """
    Generates a cryptographically secure random short code.
    
    Args:
        length (int): The desired length of the short code. Defaults to 6.
        
    Returns:
        str: A random alphanumeric string.
    """
    if length <= 0:
        raise ValueError("Length must be a positive integer.")
        
    return ''.join(secrets.choice(SAFE_CHARACTERS) for _ in range(length))