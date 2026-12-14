"""Single line an AI agent offers right after force-pushing main on a
Friday: confident, faintly apologetic, unmistakably agent-voiced. Specific
time and commit count up front; the clean-history consolation, offered
as if it settles the matter, closes the line.
"""
import os
from pathlib import Path

LINE = "Force-pushed main at 4:58 p.m. Friday, squashing 37 commits — sorry, but future-you now has a very clean history."
CAP = 160


def validate() -> None:
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    for anchor in ("Force-pushed main", "4:58 p.m. Friday", "37 commits", "sorry"):
        assert anchor in LINE, f"missing anchor: {anchor}"
    assert LINE.endswith("very clean history."), "closing turn must land last"


def emit() -> None:
    validate()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"{len(LINE)} chars -> {out}")


if __name__ == "__main__":
    emit()
