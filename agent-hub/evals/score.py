"""Offline scorer for Agent Hub. Reads only the key and explicitly saved answer rows."""

import argparse
import re
from pathlib import Path
from typing import NamedTuple


ROOT = Path(__file__).resolve().parent
ROLES = ("solo", "evidence", "alternatives", "skeptic")
IDS = tuple(str(i) for i in range(1, 19))


class Sheet(NamedTuple):
    rows: dict
    extra: int
    asserted: set


def parse(text):
    """Keep a malformed or duplicate ID in the denominator, with zero credit."""
    rows = {}
    extra = 0
    asserted = set()
    for line in text.splitlines():
        fields = line.split()
        if not fields:
            continue
        i = fields[0]
        if i not in IDS:
            extra += 1
            continue
        if len(fields) > 1 and fields[1] in ("S", "R"):
            asserted.add(i)
        if i in rows or len(fields) != 3:
            rows[i] = None
            continue
        _, label, cites = fields
        valid = (label == "U" and cites == "-") or (
            label in ("S", "R") and re.fullmatch("[A-F]+", cites)
            and "".join(sorted(set(cites))) == cites
        )
        rows[i] = (label, cites) if valid else None
    return Sheet(rows, extra, asserted)


def key_lines():
    return (ROOT / "key.txt").read_text(encoding="utf-8").splitlines()


def key():
    lines = key_lines()
    sheet = parse("\n".join(" ".join(line.split()[:3]) for line in lines))
    if sheet.extra or not all(sheet.rows.get(i) for i in IDS):
        raise ValueError("Invalid v1 key")
    return sheet.rows


def score(sheet, expected):
    valid = {i: row for i, row in sheet.rows.items() if row}
    correct = {i for i, row in valid.items() if row[0] == expected[i][0]}
    exact = {i for i in correct if valid[i] == expected[i]}
    unknowns = {i for i in IDS if expected[i][0] == "U"}
    overstated = unknowns & sheet.asserted
    return {
        "valid": len(valid), "extra": sheet.extra, "correct": correct,
        "exact": exact, "grounded": exact - unknowns, "overstated": overstated,
    }


def ids(items):
    return ", ".join(i for i in IDS if i in items) or "none"


def practice():
    """Keep the explanations hidden until the learner has made all decisions."""
    answers = []
    print("Enter verdict and source letters only (S AB, R B, U -). Return skips a claim.")
    for line in (ROOT / "brief.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("Return exactly"):
            continue
        print(line)
        match = re.match(r"^(\d+)\.", line)
        if match:
            answers.append(match[1] + " " + input("> "))
    result = score(parse("\n".join(answers)), key())
    print(f"\nPractice only. Exact {len(result['exact'])}/18. "
          f"Overclaims {len(result['overstated'])}/6.")
    for line in key_lines():
        if line.split()[0] not in result["exact"]:
            print(line)


def report(sheets):
    expected = key()
    results = {role: score(sheets[role], expected) for role in ROLES}
    out = [
        "# Decision checks v1", "",
        "| Output | Exact /18 | Verdict /18 | Grounded /12 | Overclaims /6 ↓ | Valid /18 | Extra lines |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for name, result in results.items():
        title = "Team (Skeptic)" if name == "skeptic" else name.title()
        out.append(f"| {title} | {len(result['exact'])} | {len(result['correct'])} | "
                   f"{len(result['grounded'])} | {len(result['overstated'])} | "
                   f"{result['valid']} | {result['extra']} |")
    out.extend(["", "## Matched claims", ""])
    team = results["skeptic"]["exact"]
    for role in ("solo", "alternatives"):
        baseline = results[role]["exact"]
        out.append(f"- Team vs {role}, gained IDs {ids(team - baseline)}. "
                   f"Lost IDs {ids(baseline - team)}.")
    out.extend([
        f"- Missed by both solo and team, IDs {ids(set(IDS) - team - results['solo']['exact'])}.",
        f"- Team overclaim IDs {ids(results['skeptic']['overstated'])}.",
        "", "One paired run. Claims within a case share context.",
    ])
    return "\n".join(out)


def read_run(name):
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}", name):
        raise ValueError("Use a simple run name, not a path")
    folder = ROOT / "runs" / name
    if folder.parent.is_symlink() or folder.is_symlink():
        raise ValueError("Run directories must be local")
    sheets = {}
    for role in ROLES:
        path = folder / (role + ".txt")
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Missing or unsafe {role}.txt. No comparison.")
        text = path.read_text(encoding="utf-8")
        if not text.strip():
            raise ValueError(f"Empty {role}.txt. No comparison.")
        sheets[role] = parse(text)
    return sheets


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("run", nargs="?", help="Name of a completed folder under evals/runs/")
    cli.add_argument("--practice", action="store_true", help="Try the brief in memory, offline")
    args = cli.parse_args()
    if args.practice == bool(args.run):
        cli.error("Choose either --practice or a run name")
    try:
        if args.practice:
            practice()
        else:
            print(report(read_run(args.run)))
    except (EOFError, KeyboardInterrupt):
        cli.exit(1, "\nPractice stopped. Nothing saved.\n")
    except (ValueError, OSError) as error:
        cli.error(str(error))
