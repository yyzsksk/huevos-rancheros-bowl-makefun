import os

ENTRY = (
    "Huevos rancheros bowl: microwave black beans in chipotle salsa 90s, "
    "crack in 2 eggs, cover till yolks jam; top cheddar, Greek yogurt, "
    "tortilla chips, lime. 35g protein, 4 minutes."
)


def main():
    # Gate is 1-180 characters; keep the recipe line inside it.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
