import os

# A tiny holiday for today: name plus a doable one-line celebration.
LINE = (
    "National Warm Mug Day: hold your drink with both hands, look out "
    "a window, and do absolutely nothing for one full minute."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
