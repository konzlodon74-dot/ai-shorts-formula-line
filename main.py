"""Write the Best AI Shorts formula as a single sentence.

The formula, in four beats:

1. Hook in the first second with the payoff.
2. Cut every frame that does not earn its place.
3. Caption every word for silent scrollers.
4. End on a loop so the replay feels seamless.

Running this script writes the formula, as one sentence, to
``/output/entry.txt`` (creating the directory if needed).
"""

import os

SENTENCE = (
    "Hook in the first second with the payoff, cut every frame that does not "
    "earn its place, caption every word for silent scrollers, and end on a "
    "loop so the replay feels like the video never stopped."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
