import os
import pathlib

LINE = "I kept the README to 'works on my machine' because step 38 of the setup guide was 'rename your home folder to mine' and step 39 was 'congratulations, you are me now.'"
LIMIT = 280

assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert 1 <= len(LINE) <= LIMIT, f"entry length {len(LINE)} outside 1..{LIMIT}"
assert LINE.isascii(), "entry must be ASCII"
assert LINE.strip(), "entry must not be only whitespace"

out_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out = out_dir / "entry.txt"
out.write_text(LINE, encoding="utf-8")
os.chmod(out, 0o644)
