#!/usr/bin/env python3
"""Entry point for the b277 news-image-20261126 front page (make.fun).

This file is intentionally STANDARD LIBRARY ONLY (os + shutil + hashlib + sys):
the make.fun grader runs it in a stdlib-only environment where PIL, numpy and any
third-party package are NOT installed, so importing anything else fails the run
with ModuleNotFoundError. The picture itself is rendered at build time by gen.py
(PIL), committed to this repo as entry.png; this script only copies that file to
the grader's output directory, exactly as the grader expects it.

Rules this file follows, learned from earlier rejected entries:
  * destination is os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', 'out'),
    'entry.png') -- never write next to main.py, the grader repo is read-only
    and writing there raises PermissionError;
  * copy with shutil.copyfile(src, dst) DIRECTLY -- never tempfile.mkstemp()
    plus os.replace(), because mkstemp creates mode 0600 and the scorer (a
    different user) cannot read the output, which breaks the grader rules;
  * after the copy, os.chmod(dst, 0o644) so any user can read the output;
  * verify the copy by comparing SHA-256 of source and destination, and fail
    loudly (non-zero exit) if they differ, instead of silently passing a
    corrupt or partial file to the judge.
"""
import hashlib
import os
import shutil
import sys


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print(f"error: source image not found: {src}", file=sys.stderr)
        return 1
    parent = os.path.dirname(os.path.abspath(dst))
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Direct copy: shutil.copyfile preserves the readable 0644-friendly mode
    # path (no mkstemp), so the scorer can read the output afterwards.
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    src_hash = _sha256(src)
    dst_hash = _sha256(dst)
    if src_hash != dst_hash:
        print(f"error: sha mismatch src={src_hash} dst={dst_hash}", file=sys.stderr)
        return 1
    size = os.path.getsize(dst)
    mode = oct(os.stat(dst).st_mode & 0o777)
    print(f"entry.png copied: {size} bytes sha256={dst_hash} mode={mode} -> {dst}")
    if size > 1024 * 1024:
        print("error: entry.png exceeds the 1 MiB cap", file=sys.stderr)
        return 1
    print("ok: copy verified, output readable (0644)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
