import os

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
ENTRY_TEXT = "BUG: App refuses to accept 'Password123' after I shared it in the team chat and someone changed it"


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
