import json

with open("data/sample_candidates.json", "r", encoding="utf-8") as f:
    candidates = json.load(f)

for candidate in candidates[:10]:

    print("=" * 50)

    print(candidate["candidate_id"])

    print(
        candidate["profile"]["current_title"],
        "-",
        candidate["profile"]["years_of_experience"],
        "years"
    )

    print("Open To Work:",
          candidate["redrob_signals"]["open_to_work_flag"])

    print("Notice:",
          candidate["redrob_signals"]["notice_period_days"])

    print("Skills:")

    for skill in candidate["skills"][:5]:
        print(" -", skill["name"])

    print()