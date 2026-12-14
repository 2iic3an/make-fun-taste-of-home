# Taste of Home: One Line, One Trick
# Tomato-and-egg, the way home actually makes it: scallion oil, jammy
# tomatoes, a pinch of sugar, eggs folded in last so they stay soft.
# The trick is sequencing, not ingredients: nothing fancy, just order.
import os

ENTRY = "Mom's tomato-and-egg: scramble the eggs soft in scallion oil, cook the tomatoes down to a jam with a pinch of sugar, then fold \u2014 it should taste like being forgiven."

def main():
    # One line out, exactly as judged; no trailing explanation.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
