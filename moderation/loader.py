from PIL import Image
import io
import requests

def load_image(image_input):
    if isinstance(image_input, str):
        if image_input.startswith("http"):
            response = requests.get(image_input, timeout=5)
            response.raise_for_status()
            return Image.open(io.BytesIO(response.content)).convert("RGB")
        return Image.open(image_input).convert("RGB")

    if isinstance(image_input, bytes):
        return Image.open(io.BytesIO(image_input)).convert("RGB")

    raise ValueError("Unsupported image input type")
