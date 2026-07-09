"""
URL Validation Utilities.
Provides functions to validate and sanitize URLs.
"""
from urllib.parse import urlparse

def is_valid_url(url: str) -> bool:
    """
    Validates if the given string is a properly formatted HTTP/HTTPS URL.
    
    Args:
        url (str): The URL string to validate.
        
    Returns:
        bool: True if valid, False otherwise.
    """
    # Professional touch: Early return for empty or invalid types
    if not url or not isinstance(url, str):
        return False
        
    try:
        result = urlparse(url)
        # Check if scheme and netloc are present, and scheme is strictly http/https
        return all([result.scheme, result.netloc]) and result.scheme in ['http', 'https']
    except (ValueError, AttributeError):
        return False