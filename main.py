"""Dev Horror entry: writes exactly one horror sentence for developers."""
import os

LINE = (
    "At 3 a.m. the deploy succeeded, every test turned green, and then production "
    "whispered my name from a log line I had deleted ten years ago."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
