import os

TEXT = (
    "Bitcoin closes 6 December at $54,400. Today's 12% flush to $50,923 "
    "found buyers, and the bounce off that low sets up a 38.2% retracement "
    "of the $9,080 drop, landing at $54,400. If the close instead falls "
    "under $50,900, the bounce failed and the call is wrong."
)


def main():
    out_dir = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    if out_dir.endswith(".txt"):
        path = out_dir
        directory = os.path.dirname(path) or "."
    else:
        directory = out_dir
        path = os.path.join(directory, "entry.txt")
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
