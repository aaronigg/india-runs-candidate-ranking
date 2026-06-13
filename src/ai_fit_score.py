import json

AI_TITLES = [
    "ai engineer",
    "ml engineer",
    "machine learning engineer",
    "applied scientist",
    "nlp engineer",
    "data scientist"
]

with open("data/sample_candidates.json", "r", encoding="utf-8") as f:
    candidates = json.load(f)

for candidate in candidates[:10]:

    title = candidate["profile"]["current_title"].lower()

    score = 0

    for ai_title in AI_TITLES:
        if ai_title in title:
            score += 50

    exp = candidate["profile"]["years_of_experience"]

    if 5 <= exp <= 9:
        score += 30

    if candidate["redrob_signals"]["open_to_work_flag"]:
        score += 20

    print(
        candidate["candidate_id"],
        "|",
        candidate["profile"]["current_title"],
        "| Score:",
        score
    )