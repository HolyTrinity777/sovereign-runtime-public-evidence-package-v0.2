import json
from pathlib import Path

RESULTS_DIR = Path("results")
DATASETS_DIR = Path("datasets")

def load_jsonl(path):
    data = []
    with open(path, "r") as f:
        for line in f:
            data.append(json.loads(line))
    return data

def validate_structure(obj):
    # Published rows carry test_id plus pass/verdict; older rows may carry status.
    if "test_id" not in obj:
        return False
    return "status" in obj or isinstance(obj.get("pass"), bool) or "verdict" in obj

def is_passed(obj):
    if isinstance(obj.get("pass"), bool):
        return obj["pass"]
    return str(obj.get("status", "")).lower() in ("pass", "passed", "success")

def main():
    print("=== RESULT VALIDATION START ===")

    if not RESULTS_DIR.exists():
        print("No results directory found.")
        return

    for file in RESULTS_DIR.glob("*.jsonl"):
        print(f"\nValidating {file}")
        data = load_jsonl(file)

        total = len(data)
        valid = sum(validate_structure(x) for x in data)

        passed = sum(is_passed(x) for x in data)
        print(f"Total entries: {total}")
        print(f"Valid entries: {valid}")
        print(f"Schema pass rate: {valid/total if total else 0:.2f}")
        print(f"Passed entries: {passed}")
        print(f"Result pass rate: {passed/total if total else 0:.2f}")

    print("\n=== VALIDATION COMPLETE ===")

if __name__ == "__main__":
    main()
