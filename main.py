"""One-line recipe for the perfect pancakes; writes entry.txt."""
import os

LINE = "Whisk 2 cups flour, 2 tbsp sugar, 1 tbsp baking powder, 1.5 cups milk, 1 egg and melted butter; rest 10 min, ladle onto medium pan, flip when bubbles pop and edges set — don't press."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    print(len(LINE))

if __name__ == "__main__":
    main()
