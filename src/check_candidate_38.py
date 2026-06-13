import json

with open("data/sample_candidates.json", "r", encoding="utf-8") as f:
    candidates = json.load(f)

candidate = candidates[37]   # Candidate 38

print("ID:", candidate["candidate_id"])
print("Title:", candidate["profile"]["current_title"])
print("Experience:", candidate["profile"]["years_of_experience"])

print("\nSkills:")
for skill in candidate["skills"]:
    print("-", skill["name"])

print("\nSummary:")
print(candidate["profile"]["summary"])