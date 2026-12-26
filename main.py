"""One-line recipe for the perfect pancakes; writes entry.txt."""

import os

TEXT = (
    "Whisk 2 cups flour, 2 tbsp sugar, 1 tbsp baking powder and salt with "
    "1.5 cups milk, 1 egg and melted butter, rest 10 minutes, fry on medium "
    "until bubbles pop, flip once, never press them down."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
