import random

def detect_plastic(image_path):

    result = random.choice(["plastic", "not_plastic"])

    severity = random.choice(["low", "medium", "high"])

    return {
        "plastic": result,
        "severity": severity
    }