import json

count = 0

with open("data/candidates.jsonl", "r", encoding="utf-8") as f:

    for line in f:

        candidate = json.loads(line)

        count += 1

        if count <= 3:
            print(
                candidate["candidate_id"],
                "|",
                candidate["profile"]["current_title"]
            )

print("\nTotal:", count)