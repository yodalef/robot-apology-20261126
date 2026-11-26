import os

LINE = "I apologize for vacuuming up your wedding ring, your left sock, and the cat's dignity; two of the three have been recovered, and the cat has been offered a formal settlement."


LIMIT = 400


def validated_line():
    line = LINE
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= LIMIT, f"entry must be 1..{LIMIT} characters"
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validated_line() + "\n")


if __name__ == "__main__":
    main()
