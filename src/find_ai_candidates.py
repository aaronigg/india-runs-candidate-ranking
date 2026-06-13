import json

AI_KEYWORDS = [
    "ai",
    "machine learning",
    "ml",
    "data scientist",
    "nlp",
    "applied scientist"
]

with open("data/sample_candidates.json", "r", encoding="utf-8") as f:
    candidates = json.load(f)

for candidate in candidates:

    title = candidate["profile"]["current_title"].lower()

    for keyword in AI_KEYWORDS:
        if keyword in title:
            print(
                candidate["candidate_id"],
                "|",
                candidate["profile"]["current_title"],
                "|",
                candidate["profile"]["years_of_experience"]
            )
            break