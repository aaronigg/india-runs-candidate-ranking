import json

TARGET_SKILLS = [
    "embeddings",
    "information retrieval",
    "retrieval",
    "sentence transformers",
    "pinecone",
    "faiss",
    "weaviate",
    "qdrant",
    "ranking",
    "recommendation"
]

BAD_TITLES = [
    "accountant",
    "marketing",
    "designer",
    "hr",
    "customer support",
    "mechanical",
    "civil"
]

with open("data/sample_candidates.json", "r", encoding="utf-8") as f:
    candidates = json.load(f)

results = []

for candidate in candidates:

    score = 0

    # Experience
    exp = candidate["profile"]["years_of_experience"]

    if 5 <= exp <= 9:
        score += 30

    # Title
    title = candidate["profile"]["current_title"].lower()

    for bad in BAD_TITLES:
        if bad in title:
            score -= 40

    if "recommendation" in title:
        score += 40

    if "machine learning" in title:
        score += 30

    if "ai" in title:
        score += 30

    # Skills
    skills = [
        s["name"].lower()
        for s in candidate["skills"]
    ]

    for target in TARGET_SKILLS:
        for skill in skills:
            if target in skill:
                score += 10

    # Signals
    signals = candidate["redrob_signals"]

    if signals["open_to_work_flag"]:
        score += 20

    if signals["willing_to_relocate"]:
        score += 10

    results.append(
        (
            score,
            candidate["candidate_id"],
            candidate["profile"]["current_title"]
        )
    )

# Sort all results
results.sort(reverse=True)

print("\nTOP 10 CANDIDATES\n")

for i, r in enumerate(results[:10], start=1):
    print(
        i,
        "|",
        r[1],
        "|",
        r[2],
        "| Score:",
        r[0]
    )