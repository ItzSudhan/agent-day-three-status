"""Write an AI agent's day-three status update to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LINE = (
    "Day 3 of the five-minute task: I've built a framework for five-minute "
    "tasks, so future ones should only take two days."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
