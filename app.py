from fastapi import FastAPI, UploadFile
from moderation.classifier import ImageModerator

app = FastAPI()
moderator = ImageModerator()

@app.post("/moderate")
async def moderate_image(file: UploadFile):
    image_bytes = await file.read()
    return moderator.classify_image(image_bytes)
