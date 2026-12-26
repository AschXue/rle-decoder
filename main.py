"""Fastest run-length decoder in Python 3.13.

Reads the sole /input/<id>.in (one line of pairs like a3b2c1) and
writes the decoded string plus a single LF to /output/<id>.out.

Speed: one C-level regex pass splits the input into tokens, and a
dict subclass memoizes each distinct token's expansion, so repeated
letter/count pairs are decoded once and the rest is hash lookups
driven by map() in C, finished with a single join and one write.
"""

import os
import re

TOKENS = re.compile(rb"[a-z][0-9]+")


class Expansions(dict):
    def __missing__(self, token):
        expanded = token[:1] * int(token[1:])
        self[token] = expanded
        return expanded


def decode(data):
    return b"".join(map(Expansions().__getitem__, TOKENS.findall(data))) + b"\n"


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name.rsplit(".", 1)[0] + ".out", "wb") as f:
        f.write(decode(data))


if __name__ == "__main__":
    main()
