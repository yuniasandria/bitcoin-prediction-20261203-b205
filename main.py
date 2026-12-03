import os

TEXT = (
    "Bitcoin closes 6 December at $54,400. Today's 12% flush to "
    "$50,923 found buyers, and the bounce off that low sets up a "
    "38.2% retracement of the $9,080 drop, landing at $54,400. If "
    "the close instead falls under $50,900, the bounce failed and "
    "the call is wrong."
)


def main():
    if len(TEXT) != 259:
        raise SystemExit("unexpected entry length")
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="ascii") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
