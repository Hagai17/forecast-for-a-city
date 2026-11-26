import os

ENTRY = (
    "Mizzlethorpe: drizzle with no end in sight. Visibility is one neighbour. "
    "Residents greet each other by bumping gently."
)


def main():
    # The gate counts every character in entry.txt (1-120), so the file must
    # hold exactly the line: no trailing newline.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
