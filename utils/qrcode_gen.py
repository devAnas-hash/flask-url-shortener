"""
QR Code Generation Utilities.
Provides functions to generate QR codes and encode them in Base64 format.
"""
import io
import base64
import logging

try:
    import qrcode  # type: ignore[import]
except ImportError:
    qrcode = None

# Setup logger for this module
logger = logging.getLogger(__name__)

def generate_qr_base64(data_url: str) -> str:
    """
    Generates a QR code for the given URL and returns it as a Base64 encoded PNG string.
    
    Args:
        data_url (str): The URL or data to encode in the QR code.
        
    Returns:
        str: Base64 encoded string of the QR code image, or an empty string if generation fails.
    """
    if not data_url:
        logger.warning("Attempted to generate QR code for empty data.")
        return ""

    try:
        # Initialize QRCode with optimized settings and error correction
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L, # Low error correction is fine for clean URLs
            box_size=10,
            border=2,
        )
        qr.add_data(data_url)
        qr.make(fit=True)

        # Create image
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Save to in-memory buffer
        buffered = io.BytesIO()
        img.save(buffered, format="PNG")
        
        # Encode to Base64
        img_str = base64.b64encode(buffered.getvalue()).decode('utf-8')
        return img_str
        
    except Exception as e:
        # Professional touch: Catch exceptions so the app doesn't crash if QR lib fails
        logger.error(f"Failed to generate QR code for {data_url}: {e}")
        return ""