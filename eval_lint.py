import json
from lint_lib import lint

GOLDEN_FILE = "golden_lint.json"

def load_golden():
    with open(GOLDEN_FILE) as f:
        return json.load(f)                      # list of dicts from golden_lint.json

def eval():
    golden = load_golden()
    predictions = lint()                         # run full pipeline → model's answers

    # build lookup: filename → predicted category
    pred_map = {}
    for p in predictions:
        pred_map[p["filename"]] = p["category"]

    correct = 0
    total = len(golden)

    print(f"\n{'FILE':<35} {'EXPECTED':<10} {'PREDICTED':<10} {'PASS?'}")
    print("-" * 70)

    for entry in golden:
        fname    = entry["filename"]
        expected = entry["expected_category"]
        predicted = pred_map.get(fname, "MISSING")
        passed   = expected == predicted
        if passed:
            correct += 1
        print(f"{fname:<35} {expected:<10} {predicted:<10} {'✓' if passed else '✗'}")

    print("-" * 70)
    print(f"\nAccuracy: {correct}/{total} ({100 * correct // total}%)\n")

if __name__ == "__main__":
    eval()
