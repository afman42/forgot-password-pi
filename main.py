import os

LINE = "I reset it every 90 days per policy, but the Post-it with the new one now labels my late grandfather's woodworking drawings."


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    try:
        write_entry("/output/entry.txt")
    except OSError:
        # local run fallback
        write_entry(os.path.join("output", "entry.txt"))

    # self-check
    assert 1 <= len(LINE) <= 140, "line length out of range"
    assert "\n" not in LINE, "line contains newline"
    print(f"{len(LINE)} chars: {LINE}")
