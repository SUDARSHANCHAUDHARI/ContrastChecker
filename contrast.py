#!/usr/bin/env python3
"""
contrast.py — ContrastChecker helper (SudarshanTechLabs)

Computes the WCAG 2.x contrast ratio between two colours and reports AA/AAA pass/fail
for normal and large text. Operationalises CurbCut (WCAG 2.2 AA) at design/test time.
Stdlib only.

Usage:
  python3 contrast.py "#1a1d27" "#e8e9f0"     # report
  python3 contrast.py                          # dialog prompts for two colours
  python3 contrast.py --about
"""
import math
import re
import sys
import subprocess

ABOUT = ("\n  ContrastChecker v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def parse_hex(s: str):
    s = s.strip()
    if s.startswith("#"):
        s = s[1:]
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", s):
        return None
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def _lin(c: float) -> float:
    c /= 255.0
    # WCAG 2.x sRGB threshold (0.04045; the older 0.03928 gives identical results for 8-bit values).
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(rgb) -> float:
    r, g, b = (_lin(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(c1, c2) -> float:
    l1, l2 = luminance(c1), luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def report(a: str, b: str) -> str:
    c1, c2 = parse_hex(a), parse_hex(b)
    if not c1 or not c2:
        return "Invalid hex colour. Use e.g. #1a1d27"
    r = ratio(c1, c2)
    def mark(ok):
        return "PASS ✅" if ok else "FAIL ❌"
    # WCAG compares the unrounded ratio; truncate the display so 4.497 shows 4.49, not a "4.50" that FAILs.
    shown = math.floor(r * 100 + 1e-9) / 100
    lines = [
        f"Contrast: {shown:.2f}:1",
        f"  AA  normal (≥4.5): {mark(r >= 4.5)}",
        f"  AA  large  (≥3.0): {mark(r >= 3.0)}",
        f"  AAA normal (≥7.0): {mark(r >= 7.0)}",
        f"  AAA large  (≥4.5): {mark(r >= 4.5)}",
    ]
    return "\n".join(lines)


def osascript(script: str, *args: str) -> subprocess.CompletedProcess:
    # Values go in as argv, never into the script text, so typed quotes can't inject AppleScript.
    return subprocess.run(["osascript", "-e", f"on run argv\n{script}\nend run", *args],
                          capture_output=True, text=True)


def ask(prompt: str, default: str) -> str:
    r = osascript('text returned of (display dialog (item 1 of argv) default answer (item 2 of argv) '
                  'with title "ContrastChecker")', prompt, default)
    return r.stdout.strip() if r.returncode == 0 else ""


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--about":
        print(ABOUT)
        return
    if len(sys.argv) >= 3:
        print(report(sys.argv[1], sys.argv[2]))
        return
    fg = ask("Foreground colour (hex):", "#e8e9f0")
    if not fg:
        return
    bg = ask("Background colour (hex):", "#1a1d27")
    if not bg:
        return
    osascript('display dialog (item 1 of argv) with title (item 2 of argv) buttons {"OK"} default button "OK"',
              report(fg, bg), f"ContrastChecker · {fg} on {bg}")


if __name__ == "__main__":
    main()
