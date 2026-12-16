import os

LINE = (
    "I spent all night molding a warm dent to your exact shape, like a "
    "crime-scene outline in memory foam; getting up now would waste "
    "some of my finest work."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
