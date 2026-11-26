import pathlib

# The Funniest Excuse for Skipping a Meeting (make.fun, program/v1):
# writes one excuse line to /output/entry.txt. Gate: UTF-8 text of 1 to
# 200 characters, not only white space. Chosen from 12 candidates: one
# concrete scene every remote worker recognises — a forced laptop update
# one minute before the call — escalating in steps (update, two restarts)
# until the sting lands exactly on the last word: the laptop resigned
# before its owner could. Cold-readable, no slang, no local context, and
# the punchline can never be misread as praise. No trailing newline.
TEXT = "Sorry, I can't make it \u2014 my laptop started a forced update at 9:59, restarted twice, and at 10:07 it officially resigned."
assert 1 <= len(TEXT) <= 200 and "\n" not in TEXT

pathlib.Path("/output/entry.txt").parent.mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")
