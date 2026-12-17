import os

ENTRY = """1. Off the heat now, lid on, rest 10 minutes: steam loosens the top layer without stirring scorch upward.
2. Spoon only the pale top rice into a clean bowl, stopping well above the dark crust; never scrape the bottom.
3. Fluff once, cover 5 minutes with a damp towel and a bread slice on top to absorb the burnt smell.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
