import csv
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent


def evaluate():
    with (ROOT / "data/calls.csv").open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    if not rows:
        raise ValueError("No cases found")
    script = """
        import { readFileSync } from 'node:fs';
        import { detectSentiment } from './src/utils/sentiment.ts';
        const texts = JSON.parse(readFileSync(0, 'utf8'));
        console.log(JSON.stringify(texts.map(t => detectSentiment(t).sentiment)));
    """
    result = subprocess.run(
        ["node", "--experimental-strip-types", "--input-type=module", "-e", script],
        cwd=ROOT, input=json.dumps([r["transcript"] for r in rows]),
        text=True, stdout=subprocess.PIPE, check=True,
    )
    labels = json.loads(result.stdout)
    if len(labels) != len(rows):
        raise ValueError("Missing predictions")
    return [dict(r, predicted=p) for r, p in zip(rows, labels)]


if __name__ == "__main__":
    cases = evaluate()
    for case in cases:
        print("{id} expected={expected} predicted={predicted}".format(**case))
    passed = sum(c["expected"] == c["predicted"] for c in cases)
    print(f"{passed}/{len(cases)} regression checks passed")
    raise SystemExit(int(passed != len(cases)))
