import os

LINE = (
    "Fourth opening since 2 AM and you're still whispering to the "
    "cheesecake like it might say yes this time."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
    data = (LINE + "\n").encode("utf-8")
    assert len(data) <= 181, "entry byte length over gate"
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
