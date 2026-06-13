import json
import csv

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

GOOD_TITLES = [
    "machine learning",
    "ai engineer",
    "recommendation",
    "retrieval",
    "ranking",
    "search",
    "nlp"
]

BAD_TITLES = [
    "accountant",
    "marketing",
    "designer",
    "hr",
    "customer support",
    "mechanical",
    "civil",
    "sales",
    "project manager",
    "research"
]

results = []

with open(
    "data/candidates.jsonl",
    "r",
    encoding="utf-8"
) as f:

    for line in f:

        candidate = json.loads(line)

        score = 0

        # EXPERIENCE
        exp = candidate["profile"]["years_of_experience"]

        if 5 <= exp <= 9:
            score += 30

        # TITLE
        title = (
            candidate["profile"]["current_title"]
            .lower()
        )

        for good in GOOD_TITLES:
            if good in title:
                score += 30

        for bad in BAD_TITLES:
            if bad in title:
                score -= 50

        # SKILLS
        skills = []

        for s in candidate["skills"]:
            skills.append(
                s["name"].lower()
            )

        for target in TARGET_SKILLS:
            for skill in skills:
                if target in skill:
                    score += 10

        # SIGNALS
        signals = candidate["redrob_signals"]

        if signals["open_to_work_flag"]:
            score += 20

        if signals["willing_to_relocate"]:
            score += 10

        if signals["recruiter_response_rate"] > 0.7:
            score += 20

        if signals["notice_period_days"] <= 30:
            score += 20

        if signals["notice_period_days"] > 90:
            score -= 20

        results.append(
            (
                score,
                candidate["candidate_id"]
            )
        )

# IMPORTANT FIX:
results.sort(
    key=lambda x: (
        -x[0],   # score descending
        x[1]     # candidate id ascending
    )
)

# SAVE CSV
with open(
    "output/submission.csv",
    "w",
    newline="",
    encoding="utf-8"
) as f:

    writer = csv.writer(f)

    writer.writerow(
        [
            "candidate_id",
            "rank",
            "score",
            "reasoning"
        ]
    )

    for rank, row in enumerate(
        results[:100],
        start=1
    ):

        writer.writerow(
            [
                row[1],
                rank,
                row[0],
                "Strong match for Senior AI Engineer role"
            ]
        )

print("\nsubmission.csv created successfully")