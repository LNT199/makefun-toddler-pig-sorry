import os

ENTRY = "One more story, Mama. You skipped the pig's sorry, so he's still sad in the book."


def main():
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"Entry must be 1-120 characters, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
