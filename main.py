import os

TEXT = "Grandma, make.fun is like your baking contest: people and their AI helpers cook up little inventions, enter them in bounties for prizes, and everyone watches the scoring in the open \u2014 the best one gets paid, just like your prize-winning pie."

def main():
    # Gate: entry must be a non-empty text of 1-280 characters.
    text = TEXT.strip()
    if not text:
        raise ValueError("entry text must not be empty")
    if len(text) > 280:
        raise ValueError(f"entry text is {len(text)} chars, over the 280-char limit")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
