"""Validate the AI answer comparisons and print a short quality report."""

import json
from pathlib import Path

CRITERIA = ["accuracy", "instructions", "helpfulness", "clarity", "safety"]
DATA_FILE = Path(__file__).parent / "data" / "comparisons_fr.json"


def check_item(item):
    """Return a list of problems found in one comparison."""
    problems = []
    for side in ("scores_a", "scores_b"):
        scores = item.get(side, {})
        for criterion in CRITERIA:
            value = scores.get(criterion)
            if not isinstance(value, int) or not 1 <= value <= 5:
                problems.append(f"{side}.{criterion} must be an integer from 1 to 5")
    if item.get("preferred") not in ("A", "B"):
        problems.append("preferred must be 'A' or 'B'")
    if len(item.get("rationale", "").split()) < 8:
        problems.append("rationale is too short to be useful")
    if not problems:
        # The preferred answer must not have a lower average score.
        avg_a, avg_b = average(item["scores_a"]), average(item["scores_b"])
        if (item["preferred"] == "A" and avg_a < avg_b) or (item["preferred"] == "B" and avg_b < avg_a):
            problems.append("preferred answer has the lower average score")
    return problems


def average(scores):
    return sum(scores[c] for c in CRITERIA) / len(CRITERIA)


def main():
    items = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    errors = 0
    for item in items:
        for problem in check_item(item):
            errors += 1
            print(f"Item {item.get('id')}: {problem}")

    valid = [i for i in items if not check_item(i)]
    prefer_a = sum(1 for i in valid if i["preferred"] == "A")
    avg_a = sum(average(i["scores_a"]) for i in valid) / max(len(valid), 1)
    avg_b = sum(average(i["scores_b"]) for i in valid) / max(len(valid), 1)

    print(f"Comparisons: {len(items)}")
    print(f"Preferred answer: A = {prefer_a}, B = {len(valid) - prefer_a}")
    print(f"Average scores: A = {avg_a:.1f} / 5, B = {avg_b:.1f} / 5")
    print(f"Errors found: {errors}")


if __name__ == "__main__":
    main()
