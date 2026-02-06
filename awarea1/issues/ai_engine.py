import re


# -----------------------
# HELPERS
# -----------------------
def clean_text(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip().lower())


# -----------------------
# TITLE GENERATION
# -----------------------
def generate_title(description: str):
    desc = clean_text(description)

    keywords = {
        "pothole": "Road Damage",
        "garbage": "Garbage Accumulation",
        "water": "Water Leakage",
        "street light": "Street Light Issue",
        "accident": "Road Safety Hazard",
        "drain": "Drainage Problem",
        "sewage": "Sewage Overflow",
    }

    for key, title in keywords.items():
        if key in desc:
            return f"{title} Reported by Citizen"

    return "Public Issue Reported"


# -----------------------
# ISSUE EXPLANATION
# -----------------------
def explain_issue(description: str):
    desc = clean_text(description)

    if "pothole" in desc or "road" in desc:
        return (
            "This issue relates to road safety. Damaged roads can cause "
            "accidents and vehicle damage. Authorities usually inspect "
            "the area and repair the road surface."
        )

    if "garbage" in desc or "waste" in desc:
        return (
            "This issue concerns public cleanliness. Accumulated waste "
            "can cause health risks and environmental pollution. "
            "Municipal workers are typically assigned to clear the waste."
        )

    if "water" in desc or "leak" in desc:
        return (
            "This issue is related to water supply infrastructure. "
            "Water leakage can lead to wastage and road damage. "
            "Authorities usually inspect pipelines and repair leaks."
        )

    if "electric" in desc or "power" in desc:
        return (
            "This issue involves electrical infrastructure. "
            "Faulty wiring or power outages can pose safety risks. "
            "Technicians will usually inspect and restore service."
        )

    return (
        "This is a civic issue reported by a citizen. "
        "The responsible department will review the issue "
        "and take necessary action."
    )


# -----------------------
# MOOD DETECTION
# -----------------------
def detect_mood(description: str):
    desc = clean_text(description)

    angry_words = [
        "angry", "worst", "terrible", "useless",
        "hate", "danger", "furious", "disgusting"
    ]

    concern_words = [
        "please", "request", "urgent",
        "concern", "help", "kindly"
    ]

    if any(word in desc for word in angry_words):
        return "Angry 😠"

    if any(word in desc for word in concern_words):
        return "Concerned 😟"

    return "Neutral 😐"
