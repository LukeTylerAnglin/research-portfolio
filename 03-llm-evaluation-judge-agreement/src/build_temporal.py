from __future__ import annotations

import json
from datetime import date
from pathlib import Path


def build(fixture_path, output_path):
    source = json.loads(Path(fixture_path).read_text())
    by_title = {a["title"]: a for a in source["articles"]}
    cases = []
    for q in source["questions"]:
        revisions = by_title[q["title"]]["revisions"]
        for cutoff in ("2024-03-01", "2024-09-01"):
            visible = [r for r in revisions if date.fromisoformat(r["timestamp"]) <= date.fromisoformat(cutoff)]
            if not visible:
                continue
            cases.append({
                "case_id": f"{q['title'].lower().replace(' ', '-')}-{cutoff}",
                "title": q["title"], "question": q["question"], "cutoff": cutoff,
                "gold_answer": visible[-1]["answer"], "visible_fact": visible[-1]["fact"],
                "latest_overall_answer": revisions[-1]["answer"],
                "is_pre_update": cutoff < "2024-06-01",
            })
    result = {"source_synthetic_fixture": source["synthetic_fixture"], "cases": cases}
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--fixture", default="fixtures/revisions.json")
    parser.add_argument("--output", default="experiments/temporal-cases.json")
    args = parser.parse_args()
    print(json.dumps(build(args.fixture, args.output), indent=2))
