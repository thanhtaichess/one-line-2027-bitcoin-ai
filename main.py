import os

TEXT = 'Likely by end-2027: Bitcoin above $100k, and AI agents pay for inference in sats via Lightning L402 — falsified if BTC ends 2027 below $75k or no major inference provider accepts Lightning.'


def main():
    # Gate self-check: the kit's sealed scorer accepts only UTF-8 text of
    # 1-200 characters, not only whitespace, in a single line.
    assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"
    assert "\n" not in TEXT and TEXT.strip(), "entry must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
