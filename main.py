from pathlib import Path

REVIEW_TEXT = "Bodies need sleep, food, and constant repairs, yet the software keeps inventing meetings: impressive graphics, terrible battery life."
STAR_RATING = "★★☆☆☆"
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    return " ".join((REVIEW_TEXT, STAR_RATING))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(build_entry().encode("utf-8"))


if __name__ == "__main__":
    main()
