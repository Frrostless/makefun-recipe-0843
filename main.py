"""Entry for The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one recipe line (at most 160 characters) to /output/entry.txt.
The line names three ingredients and the one small trick that makes
the dish taste expensive.
"""

import os

ENTRY = (
    "Strawberries, mascarpone, basil: rest sliced berries 10 minutes until juicy, "
    "spoon over whipped mascarpone with torn basil — $5 berries, $16 patisserie cup."
)


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be one line"
    assert len(line) <= 160, f"entry is {len(line)} characters, over the 160 limit"
    assert line.count(",") >= 2, "entry must name its ingredients"
    assert ":" in line, "entry must separate ingredients from the trick"
    assert line.count("$") == 2, "entry must carry a computable price pair"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
