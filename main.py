import os

TEXT = "Bitcoin closes 6 December at $54,400. Today's 12% flush to $50,923 found buyers, and the bounce off that low sets up a 38.2% retracement of the $9,080 drop, landing at $54,400. If the close instead falls under $50,900, the bounce failed and the call is wrong."


def main():
    out = os.environ.get("ENTRY_OUT", "/output")
    if os.path.basename(out) == "entry.txt":
        path = out
    else:
        path = os.path.join(out, "entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    assert len(TEXT) == 259
    with open(path, "w", encoding="ascii") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
