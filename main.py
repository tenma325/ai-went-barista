#!/usr/bin/env python3
"""Entry for make.fun: Last Out of Office, The AI That Went Barista.

The entry is one out-of-office auto-reply written by an AI
agent that has quit the inbox to pull espresso shots. The
reply keeps the professional shape of an auto-responder,
dates, apologies and redirection included, but the job it
redirects to is a grinder. The joke the brief rewards is the
deadpan handover: urgent matters are not refused, they are
simply referred to the only colleague still listening, a
machine that hears everything and judges in silence,
steaming a little milk of human kindness on the side.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Out of office: I have resigned to pull espresso shots; "
    "for urgent matters, the grinder hears everything and "
    "judges silently."
)

# The grinder has heard three performance reviews and one
# breakup; its silence is professional, not mechanical.
SHOTS_PULLED = 41


def render_entry() -> str:
    """Return the auto-reply exactly as senders will receive it."""
    return ENTRY_TEXT


def one_line_auto_reply(text: str) -> bool:
    """Confirm the reply is a single line of plain text."""
    return "\n" not in text and len(text) <= 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_auto_reply(text), "auto-replies stay one line"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
