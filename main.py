"""A reusable cold-email subject formula: trigger, tiny outcome, date, plus one filled example."""
from pathlib import Path

FORMULA = "[Name] - noticed [specific trigger]; open to [tiny outcome] by [date]?"
EXAMPLE = 'E.g. "Sam - noticed your checkout redesign; open to recovering 3% of carts by Friday?"'
ENTRY = FORMULA + " " + EXAMPLE


def main():
    assert len(ENTRY) <= 280 and len(ENTRY.split()) < 40
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output")
        out.mkdir(exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
