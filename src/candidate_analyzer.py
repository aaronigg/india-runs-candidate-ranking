import json

with open("data/sample_candidates.json", "r", encoding="utf-8") as f:
    candidates = json.load(f)

candidate = candidates[1]

print("=" * 50)
print("CANDIDATE ANALYSIS")
print("=" * 50)

print("ID:", candidate["candidate_id"])
print("Title:", candidate["profile"]["current_title"])
print("Experience:", candidate["profile"]["years_of_experience"])

print("\nTOP SKILLS:")
for skill in candidate["skills"][:10]:
    print("-", skill["name"])

print("\nBEHAVIOR SIGNALS:")
signals = candidate["redrob_signals"]

print("Open to work:", signals["open_to_work_flag"])
print("Notice period:", signals["notice_period_days"])
print("Response rate:", signals["recruiter_response_rate"])
print("Willing to relocate:", signals["willing_to_relocate"])