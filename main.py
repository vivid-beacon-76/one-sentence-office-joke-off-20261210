import os as _os

TEXT = (
    "Our manager Dave moved stand-up to 7:55 a.m. "
    "'to respect everyone's time,' "
    "then spent 40 minutes reading his slides aloud, "
    "and by 9:12 the only thing still standing was the meeting itself."
)
MAX_LEN = 199
OUT = "/output/entry.txt"
EXPECTED = "Our manager Dave moved stand-up to 7:55 a.m. 'to respect everyone's time,' then spent 40 minutes reading his slides aloud, and by 9:12 the only thing still standing was the meeting itself."


def build():
    target = TEXT
    assert target == EXPECTED, "output drifted from final line"
    assert 1 <= len(target) <= MAX_LEN, len(target)
    return target


def run():
    text = build()
    try:
        _os.makedirs("/output", exist_ok=True)
        with open(OUT, "w", encoding="utf-8") as handle:
            handle.write(text)
        _os.chmod(OUT, 0o644)
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    run()
