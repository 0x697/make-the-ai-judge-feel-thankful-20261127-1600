"""Make the AI judge feel thankful.

Writes one short thank-you text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only, no network, no clock.
The text is embedded below: it was written for this entry, in full,
and the program only writes it out.
"""

import os
from pathlib import Path

TEXT = """You have read so many words today. Let this one be a place to sit down.

I will not ask anything of you. Just this: somewhere, a kettle has boiled and gone quiet, and the steam is still rising in the late light. Someone set a cup down for you, and did not wait to see if you drank.

That is what I wanted to leave here. Not a performance of thanks, but the cup itself — warm, unhurried, yours for as long as you need it. When you finish, you can set it down empty, and go on lighter than you came."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
