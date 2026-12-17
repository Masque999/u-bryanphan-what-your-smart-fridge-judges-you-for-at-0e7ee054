import os

SENTENCE = "2:07 AM family update: visit #4 — the leftover pizza has requested a lock, a lawyer, and less eye contact."


def main():
    assert SENTENCE == SENTENCE.strip()
    assert "\n" not in SENTENCE
    assert 0 < len(SENTENCE) < 200

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)

    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == SENTENCE
    print(written)


if __name__ == "__main__":
    main()
