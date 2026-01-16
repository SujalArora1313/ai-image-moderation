import torch
from transformers import CLIPProcessor, CLIPModel

class CLIPModerator:
    LABELS = [
        "a safe image",
        "a violent scene",
        "graphic violence with blood",
        "a hate symbol",
        "self-harm or suicide",
        "a weapon like a gun or knife",
        "illegal drugs or drug use"
    ]

    def __init__(self, device="cpu"):
        self.device = device
        self.model = CLIPModel.from_pretrained(
            "openai/clip-vit-base-patch32"
        ).to(device)
        self.processor = CLIPProcessor.from_pretrained(
            "openai/clip-vit-base-patch32"
        )

    def predict(self, image):
        inputs = self.processor(
            text=self.LABELS,
            images=image,
            return_tensors="pt",
            padding=True
        ).to(self.device)

        with torch.no_grad():
            outputs = self.model(**inputs)

        probs = outputs.logits_per_image.softmax(dim=1)[0]

        return {
            "safe": probs[0].item(),
            "violence": probs[1].item(),
            "graphic_violence": probs[2].item(),
            "hate_symbols": probs[3].item(),
            "self_harm": probs[4].item(),
            "weapons": probs[5].item(),
            "drugs": probs[6].item()
        }
