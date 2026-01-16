from .config import *

def decide(scores):
    if scores["graphic_violence"] >= GRAPHIC_VIOLENCE_THRESHOLD:
        return "block"
    if scores["nudity"] >= NSFW_THRESHOLD:
        return "block"
    if scores["hate_symbols"] >= HATE_THRESHOLD:
        return "block"
    if scores["self_harm"] >= SELF_HARM_THRESHOLD:
        return "block"
    if scores["violence"] >= VIOLENCE_THRESHOLD:
        return "flag"
    if scores["weapons"] >= WEAPONS_THRESHOLD:
        return "flag"
    if scores["drugs"] >= DRUGS_THRESHOLD:
        return "flag"
    return "allow"
