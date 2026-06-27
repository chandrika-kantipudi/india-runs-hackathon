import gzip
import json

with gzip.open("candidates.jsonl.gz", "rt", encoding="utf-8") as f:
    for i, line in enumerate(f):
        candidate = json.loads(line)

        print("Candidate ID:", candidate["candidate_id"])
        print("Title:", candidate["profile"]["current_title"])
        print("Experience:", candidate["profile"]["years_of_experience"])

        skills = [skill["name"] for skill in candidate["skills"][:5]]
        print("Skills:", skills)
        print("-" * 40)

        if i == 2:
            break