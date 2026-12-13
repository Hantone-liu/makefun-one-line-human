import os

REVIEW = (
    "Five stars for the sunsets, minus three because I have to sleep "
    "through a third of the content I paid for. ★★☆☆☆"
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
