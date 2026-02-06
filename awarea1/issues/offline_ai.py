import re

DEPARTMENTS = {
    "road": [
        "pothole", "road", "street", "bridge",
        "traffic", "accident", "broken road"
    ],
    "water": [
        "water", "pipe", "leak", "no water",
        "tap", "drinking water", "supply"
    ],
    "municipality": [
        "garbage", "waste", "dump", "drain",
        "sewage", "dirty", "smell"
    ],
    "electricity": [
        "power", "current", "electric",
        "wire", "transformer", "voltage"
    ],
    "police": [
        "fight", "harassment", "unsafe",
        "crime", "thief", "robbery", "danger"
    ],
}


# ---------------------
# HELPERS
# ---------------------
def clean_text(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip().lower())


# ---------------------
# DETECT DEPARTMENT
# ---------------------
def detect_department(description: str):
    desc = clean_text(description)

    for dept, keywords in DEPARTMENTS.items():
        if any(kw in desc for kw in keywords):
            return dept

    return "municipality"   # default fallback


# ---------------------
# PRIORITY
# ---------------------
def detect_priority(description: str):
    desc = clean_text(description)

    emergency_words = ["accident", "fire", "danger", "urgent", "emergency", "injured"]
    high_words = ["huge", "big", "serious", "broken", "leak", "blocked", "flood"]
    medium_words = ["problem", "issue", "repair", "not working", "dirty"]

    if any(w in desc for w in emergency_words):
        return "Emergency"
    if any(w in desc for w in high_words):
        return "High"
    if any(w in desc for w in medium_words):
        return "Medium"

    return "Low"


# ---------------------
# TITLE
# ---------------------
def generate_title(description: str, department: str):
    desc = clean_text(description)

    if department == "road" and "pothole" in desc:
        return "Urgent Road Pothole Repair Needed"
    if department == "water" and "leak" in desc:
        return "Water Pipeline Leak Reported"
    if department == "municipality" and "garbage" in desc:
        return "Garbage Disposal Issue in Local Area"

    short = description.strip()[:45]
    return short + ("..." if len(description.strip()) > 45 else "")


# ---------------------
# FORMAL COMPLAINT
# ---------------------
def generate_formal_complaint(description: str, location: str, priority: str, department: str):
    location = location.strip() if location else "the mentioned area"

    return (
        f"I would like to formally report an issue regarding {department} in {location}. "
        f"The reported problem is: {description.strip()}. "
        f"This issue has been marked as {priority} priority, and I request immediate attention."
    )


# ---------------------
# ACTION PLAN
# ---------------------
def generate_action_plan(department: str, priority: str):
    steps = [
        "• Verify the issue at the reported location",
        "• Assign responsible staff/team",
        "• Resolve the issue and update status",
        "• Confirm completion and notify the user",
    ]

    if priority in ["High", "Emergency"]:
        steps.insert(1, "• Take immediate safety precautions")

    if department == "road":
        steps.insert(2, "• Inspect road condition and arrange repairs")
    elif department == "water":
        steps.insert(2, "• Inspect pipelines and stop leakage")
    elif department == "electricity":
        steps.insert(2, "• Inspect electrical lines and ensure safety")
    elif department == "municipality":
        steps.insert(2, "• Arrange garbage cleanup service")
    elif department == "police":
        steps.insert(2, "• Alert police and ensure public safety")

    return "\n".join(steps[:5])


# ---------------------
# MAIN FUNCTION
# ---------------------
def generate_issue_ai_data_offline(description: str, location: str = ""):
    department = detect_department(description)
    priority = detect_priority(description)
    title = generate_title(description, department)
    formal = generate_formal_complaint(description, location, priority, department)
    action = generate_action_plan(department, priority)

    return {
        "title": title,
        "department": department,
        "priority": priority,
        "formal_complaint": formal,
        "action_plan": action,
    }
