import os

ENTRY = (
    "Late, But Make It Believable turns your real reason into a boss-ready "
    "excuse in one tap. Pick traffic, tech failure, or household chaos, dial "
    "in how late you are, and get a line like: \"Sorry, my building's elevator "
    "held a staff meeting between floors and elected me note-taker.\" "
    "Adjust the tone from apologetic to absurd, save favorites, copy in one "
    "tap, and send before standup starts. Download now and arrive late with "
    "a story worth hearing."
)


def main():
    if not 1 <= len(ENTRY) <= 500:
        raise ValueError("entry outside the 1-500 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
