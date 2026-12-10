from os import chmod, makedirs

PARTS = [
    "Dave from HR booked a 'quick sync' for 4:58 p.m. on Friday, ",
    "opened with 'before we start, one more thing,' ",
    "and by 6:12 the only thing synced was everyone's resignation letter draft.",
]
TEXT = "".join(PARTS)
MAX_LEN = 199
OUT = "/output/entry.txt"


def build():
    assert 1 <= len(TEXT) <= MAX_LEN, len(TEXT)
    return TEXT


def run():
    text = build()
    try:
        makedirs("/output", exist_ok=True)
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text)
        chmod(OUT, 0o644)
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    run()
