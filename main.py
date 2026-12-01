"""One Funny Line — entry 2.

Writes one funny line for the make.fun "One Funny Line" bounty to
/output/entry.txt: a single sentence, 1-200 characters.
"""

LINE = "I asked my smart speaker to play something relaxing, and it started reading my search history out loud."


def check_line(line):
    """The sealed gate: UTF-8 text, 1-200 chars, one sentence, not blank.

    Mirrors RULES.txt: the file must be 1-200 characters and not only
    white space, and the line is a single sentence with no line breaks.
    """
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, gate is 1-200"
    assert line.strip(), "line must not be only white space"
    assert line == line.strip(), "line must not carry leading/trailing space"
    assert "\n" not in line and "\r" not in line, "line must have no line breaks"
    assert line.count(".") == 1 and line.endswith("."), "must be one sentence"
    return line


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(check_line(LINE))


if __name__ == "__main__":
    main()
