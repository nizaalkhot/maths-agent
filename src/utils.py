
from PIL import Image
import io

def is_image_clear(image_bytes):
    """
    A simple heuristic to check if the image is clear.
    This could be expanded with more sophisticated checks.
    """
    try:
        image = Image.open(io.BytesIO(image_bytes))
        # Example check: if the image is too small, it might be unclear.
        if image.width < 100 or image.height < 100:
            return False
        return True
    except Exception as e:
        return False
