import os

REVIEW = "★★☆☆☆ The sprinkler ambushed me mid-zoom, soaked my ears, and chased me through wet-grass perfume until I licked it into surrender — five-star enemy; I ate three."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
