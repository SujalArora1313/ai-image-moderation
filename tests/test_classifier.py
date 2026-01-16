from moderation.classifier import ImageModerator

def test_safe_image():
    mod = ImageModerator()
    result = mod.classify_image("tests/test_images/safe.jpg")
    assert result["decision"] in ["allow", "flag"]
