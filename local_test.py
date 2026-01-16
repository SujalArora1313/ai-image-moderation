from moderation.classifier import ImageModerator

mod = ImageModerator()

images = {
    "safe": "tests/test_images/safe.jpg",
    "nudity": "tests/test_images/nudity.jpg",
    "violence": "tests/test_images/violence.jpg",
    "hate": "tests/test_images/hate.jpg",
    "weapon": "tests/test_images/weapon.jpg",
    "drugs": "tests/test_images/drugs.jpg",
}

for label, path in images.items():
    print(f"\nTesting: {label}")
    result = mod.classify_image(path)
    print(result)
