import os

EXCUSE = (
    "Ho ho, sorry, Mia \u2014 the elves unionized at 12:04 a.m. and swapped "
    "every label, so your dollhouse went to Tank, a 6-foot biker. "
    "Tank loves it."
)


assert 1 <= len(EXCUSE) <= 200, "gate: entry.txt must be 1-200 characters"


def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    return path


if __name__ == "__main__":
    write_entry()
