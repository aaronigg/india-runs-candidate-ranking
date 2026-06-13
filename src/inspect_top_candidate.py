import json

TARGET = "CAND_0081846"

with open("data/candidates.jsonl", "r", encoding="utf-8") as f:

    for line in f:

        candidate = json.loads(line)

        if candidate["candidate_id"] == TARGET:

            print("\nID:")
            print(candidate["candidate_id"])

            print("\nTITLE:")
            print(candidate["profile"]["current_title"])

            print("\nEXPERIENCE:")
            print(candidate["profile"]["years_of_experience"])

            print("\nSUMMARY:")
            print(candidate["profile"]["summary"])

            print("\nSKILLS:")

            for s in candidate["skills"][:20]:
                print("-", s["name"])

            print("\nSIGNALS:")

            sig = candidate["redrob_signals"]

            print("Open:", sig["open_to_work_flag"])
            print("Response:", sig["recruiter_response_rate"])
            print("Notice:", sig["notice_period_days"])
            print("Relocate:", sig["willing_to_relocate"])

            break