"""One-Liner Laughs: A Beginner's Joke Bounty entry."""

import os

LINE = "My budget app called my coffee habit 'a subscription to being awake,' which felt personal from an app I downloaded for free."


def main() -> None:
    assert "\n" not in LINE, "The joke must be exactly one line."
    assert len(LINE) < 180, "The joke must be under 180 characters."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
