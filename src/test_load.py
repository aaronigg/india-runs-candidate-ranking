import json

with open("data/sample_candidates.json", "r", encoding="utf-8") as f:
    candidates = json.load(f)

print("Total candidates:", len(candidates))

first = candidates[0]

print("\nCandidate ID:", first["candidate_id"])
print("Current Title:", first["profile"]["current_title"])
print("Years of Experience:", first["profile"]["years_of_experience"])

print("\nFirst 5 Skills:")
for skill in first["skills"][:5]:
    print("-", skill["name"])