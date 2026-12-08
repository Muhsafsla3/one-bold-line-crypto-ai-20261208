"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for 2027 to /output/entry.txt.

Stdlib only. Fully deterministic: the prediction is a fixed constant
string, with no network, environment, clock, randomness, or exec calls.
"""

import os

PREDICTION = (
    "In 2027, an AI agent will close its first $10 million deal "
    "entirely onchain, paying its subcontractor agents in USDC "
    "with no human in the loop."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"


def build_prediction():
    """Return the single-line prediction for 2027."""
    return PREDICTION


def output_path():
    """Return the absolute path of the entry file."""
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def validate_prediction(text):
    """Check the prediction is one non-empty line within the limit."""
    if not text or not text.strip():
        raise ValueError("prediction must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must be a single line")
    if len(text) > 200:
        raise ValueError("prediction must be at most 200 characters")
    return text


def write_entry():
    """Write the prediction to /output/entry.txt.

    Creates /output if it does not exist yet. Writes the text exactly
    as-is, with no trailing newline. Never touches the repo at runtime
    and never removes the output directory.
    """
    text = validate_prediction(build_prediction())
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def main():
    """Build the prediction and write it to the output file."""
    write_entry()


if __name__ == "__main__":
    main()
