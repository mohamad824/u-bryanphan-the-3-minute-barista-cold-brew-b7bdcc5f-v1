import os

TEXT = (
    "100g coarse coffee (breadcrumbs) + 500g cold filtered water (1:5). "
    "Stir, cover, steep 16h at 20°C. Paper-strain; never squeeze "
    "grounds—bitter fines stay out. Dilute 1:1 water/ice."
)


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
