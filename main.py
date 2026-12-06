"""Machine-Written Warning Labels, One Line Each.

One brutally funny sentence of product warning-label copy for humans,
written in the voice of an AI that has clearly been watching us.
"""

import os

# Revision 2: "broke the product" was wordy — the machine talking about
# itself says "broke it", which tightens the rhythm (skip, break, blame)
# and keeps the "manual" callback as the punchline's final image.
ENTRY = "WARNING: This human skipped the manual, broke it, and is now writing a one-star review of the manual."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
