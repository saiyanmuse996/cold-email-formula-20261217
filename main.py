"""Subject-line scaffolding: name the trigger, shrink the ask, pin the date, show it filled in."""
from pathlib import Path

TEMPLATE = "[Name] - noticed [specific trigger]; open to [tiny outcome] by [date]?"
FILLED = 'E.g. "Sam - noticed your checkout redesign; open to recovering 3% of carts by Friday?"'
ENTRY = f"{TEMPLATE} {FILLED}"


class SubjectLine:
    def __init__(self, text: str) -> None:
        self.text = text

    def check(self) -> "SubjectLine":
        assert len(self.text) <= 280
        assert len(self.text.split()) < 40
        return self

    def save(self) -> None:
        out = Path("/output")
        try:
            out.mkdir(parents=True, exist_ok=True)
        except OSError:
            out = Path("output")
            out.mkdir(exist_ok=True)
        (out / "entry.txt").write_text(self.text + "\n", encoding="utf-8")


if __name__ == "__main__":
    SubjectLine(ENTRY).check().save()
    print(ENTRY)
