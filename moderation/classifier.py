from .loader import load_image
from .nsfw_model import NSFWDetector
from .clip_model import CLIPModerator
from .decision import decide
from .config import DEVICE

class ImageModerator:
    def __init__(self):
        self.nsfw = NSFWDetector()
        self.clip = CLIPModerator(device=DEVICE)

    def classify_image(self, image_input):
        image = load_image(image_input)

        nsfw_scores = self.nsfw.predict(image)
        clip_scores = self.clip.predict(image)

        scores = {**nsfw_scores, **clip_scores}
        decision = decide(scores)

        label = max(scores, key=scores.get)

        return {
            "label": label,
            "scores": scores,
            "decision": decision
        }
