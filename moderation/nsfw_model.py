from transformers import pipeline

class NSFWDetector:
    def __init__(self):
        self.pipe = pipeline(
            "image-classification",
            model="Falconsai/nsfw_image_detection"
        )

    def predict(self, image):
        outputs = self.pipe(image)
        scores = {o["label"].lower(): o["score"] for o in outputs}

        return {
            "nudity": scores.get("nsfw", 0.0),
            "safe_nsfw": scores.get("safe", 0.0)
        }
