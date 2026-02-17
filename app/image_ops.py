from io import BytesIO
from PIL import Image, ImageEnhance, ImageFilter

SUPPORTED_OPERATIONS = {"grayscale", "blur", "brightness", "contrast", "sharpen"}


def apply_operation(image: Image.Image, operation: str, intensity: float = 1.0) -> Image.Image:
    if operation not in SUPPORTED_OPERATIONS:
        raise ValueError(f"Unsupported operation: {operation}")

    if operation == "grayscale":
        return image.convert("L").convert("RGB")

    if operation == "blur":
        return image.filter(ImageFilter.GaussianBlur(radius=max(0.1, intensity)))

    if operation == "brightness":
        return ImageEnhance.Brightness(image).enhance(intensity)

    if operation == "contrast":
        return ImageEnhance.Contrast(image).enhance(intensity)

    if operation == "sharpen":
        return ImageEnhance.Sharpness(image).enhance(intensity)

    return image


def edit_image_bytes(raw: bytes, operation: str, intensity: float = 1.0) -> bytes:
    source = Image.open(BytesIO(raw)).convert("RGB")
    edited = apply_operation(source, operation, intensity)
    output = BytesIO()
    edited.save(output, format="PNG")
    return output.getvalue()
