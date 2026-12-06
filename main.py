from pathlib import Path


ENTRY = "I survived the party, the dog, and the 2 a.m. raid — and lost to a man who said 'I'll just have water.'"


def main():
    # Write only the exact entry line and a single trailing newline.
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
