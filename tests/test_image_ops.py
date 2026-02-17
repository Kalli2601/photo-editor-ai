from io import BytesIO

import pytest
from PIL import Image

from app.image_ops import SUPPORTED_OPERATIONS, apply_operation, edit_image_bytes


def _sample_image() -> Image.Image:
    return Image.new("RGB", (16, 16), (100, 120, 140))


@pytest.mark.parametrize("operation", sorted(SUPPORTED_OPERATIONS))
def test_apply_operation_supported(operation: str) -> None:
    out = apply_operation(_sample_image(), operation, 1.5)
    assert isinstance(out, Image.Image)
    assert out.size == (16, 16)


def test_apply_operation_rejects_unsupported() -> None:
    with pytest.raises(ValueError):
        apply_operation(_sample_image(), "unknown", 1.0)


def test_edit_image_bytes_returns_png() -> None:
    source = _sample_image()
    buffer = BytesIO()
    source.save(buffer, format="PNG")

    out = edit_image_bytes(buffer.getvalue(), "contrast", 1.8)
    edited = Image.open(BytesIO(out))
    assert edited.format == "PNG"
    assert edited.size == source.size
