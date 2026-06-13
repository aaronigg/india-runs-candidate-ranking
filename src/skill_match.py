import json

TARGET_SKILLS = [
    "Python",
    "Embeddings",
    "Vector Databases",
    "Retrieval",
    "Ranking",
    "LLM",
    "Fine-tuning",
    "Elasticsearch",
    "OpenSearch",
    "FAISS",
    "Pinecone",
    "Qdrant",
    "Weaviate"
]

with open("data/sample_candidates.json", "r", encoding="utf-8") as f:
    candidates = json.load(f)

candidate = candidates[0]

candidate_skills = [
    skill["name"].lower()
    for skill in candidate["skills"]
]

matches = []

for target in TARGET_SKILLS:
    for skill in candidate_skills:
        if target.lower() in skill:
            matches.append(target)

print("Candidate:", candidate["candidate_id"])
print("\nMatching Skills:")

for m in matches:
    print("-", m)

print("\nTotal Matches:", len(matches))