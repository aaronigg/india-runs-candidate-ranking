import json

with open("data/sample_candidates.json", "r", encoding="utf-8") as f:
    candidates = json.load(f)

for candidate in candidates:

    if "recommendation" in candidate["profile"]["current_title"].lower():

        print("=" * 50)
        print("ID:", candidate["candidate_id"])
        print("Title:", candidate["profile"]["current_title"])
        print("Experience:", candidate["profile"]["years_of_experience"])

        print("\nSkills:")
        for skill in candidate["skills"][:15]:
            print("-", skill["name"])

        print("\nSummary:")
        print(candidate["profile"]["summary"])

        print("\nBEHAVIOR SIGNALS")

        signals = candidate["redrob_signals"]

        print("Open To Work:", signals["open_to_work_flag"])
        print("Notice:", signals["notice_period_days"])
        print("Response Rate:", signals["recruiter_response_rate"])
        print("Relocate:", signals["willing_to_relocate"])
        print("Github Score:", signals["github_activity_score"])
        print("Interview Completion:", signals["interview_completion_rate"])
        print("Saved By Recruiters:", signals["saved_by_recruiters_30d"])

        break