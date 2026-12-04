from pathlib import Path

ENTRY = '$55,800 — after an 11% flush toward $50,700, BTC is holding above its $52,884 realized price; short covering into thin weekend liquidity should squeeze it toward the $55,500 reclaim, with $51,000 as invalidation.'


def main() -> None:
    """Write the entry text to the output file."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
