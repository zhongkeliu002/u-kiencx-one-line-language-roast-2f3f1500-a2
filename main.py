"""Deterministic one-line entry writer (standard library only, no network, no randomness).

Output: entry.txt, at most 160 chars.
"""
import os


ENTRY = 'JavaScript is the only language where [] + [] is an empty string, [] + {} is an object, and somehow both answers got promoted to senior engineer.'


MAX_CHARS = 160


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp.%d" % os.getpid())
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not written or not written.strip() or len(written) > MAX_CHARS or written != ENTRY:
        raise SystemExit("entry.txt failed read-back check")


if __name__ == "__main__":
    main()
