ENTRY = "Simmer 1 L dashi with 300 g chicken and 2 tbsp soy-mirin tare 20 min; boil 85 g wavy ramen noodles 90 s; top with 6:30 jammy egg, nori, scallions, chili crisp; finish with three drops toasted sesame oil before serving."


def main():
    import os

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 170 <= len(ENTRY) <= 220, "entry length out of range: %d" % len(ENTRY)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
