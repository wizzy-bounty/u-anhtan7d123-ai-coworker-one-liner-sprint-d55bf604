import os

OPENING = "My AI coworker doesn't steal my lunch"
CLOSING = "it steals my sentences and returns them with em dashes."


def render_line():
    return f"{OPENING} — {CLOSING}"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(render_line())


if __name__ == "__main__":
    main()
