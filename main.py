import os

LINE = (
    "I left my phone charging at Cafe Lumen, and by the time I got back, "
    "Marco the barista had answered you so charmingly that you two have "
    "dinner on Friday and I am the chaperone."
)


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return target


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
