import os

ENTRY = (
    "I didn't drop the connection, I staged an intervention: 41 devices, "
    "the neighbour's microwave, and my blinking light is not Morse for "
    "'add another smart fridge.'"
)


def main():
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry must be 1-200 non-whitespace chars"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
