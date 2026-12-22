#!/usr/bin/env python3
"""Lightweight WhatsApp utilities: wa.me link builder and exported chat analyzer."""

from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path
from urllib.parse import quote

CHAT_LINE_RE = re.compile(
    r"^(?:\[?\d{1,4}[/-]\d{1,2}[/-]\d{1,4},?\s+\d{1,2}:\d{2}(?::\d{2})?(?:\s?[AP]M)?\]?)\s*(?:-\s*)?([^:]+):\s*(.*)$"
)


def build_chat_link(phone: str, text: str = "") -> str:
    """Build a standard https://wa.me/ click-to-chat URL."""
    digits = re.sub(r"\D", "", phone)
    if not digits:
        raise ValueError("Phone number must contain at least one digit.")
    url = f"https://wa.me/{digits}"
    if text:
        url += f"?text={quote(text)}"
    return url


def analyze_exported_chat(content: str) -> Counter[str]:
    """Count messages per sender from an exported WhatsApp .txt chat log."""
    counts: Counter[str] = Counter()
    for line in content.splitlines():
        match = CHAT_LINE_RE.match(line.strip())
        if match:
            sender = match.group(1).strip()
            counts[sender] += 1
    return counts


def main() -> None:
    parser = argparse.ArgumentParser(description="WhatsApp helper utilities")
    subparsers = parser.add_subparsers(dest="command", required=True)

    link_parser = subparsers.add_parser("link", help="Generate a wa.me chat link")
    link_parser.add_argument("phone", help="International phone number, e.g. +14155550199")
    link_parser.add_argument("-m", "--message", default="", help="Optional pre-filled message")

    stats_parser = subparsers.add_parser("stats", help="Analyze exported WhatsApp chat .txt file")
    stats_parser.add_argument("file", type=Path, help="Path to exported chat text file")

    args = parser.parse_args()

    if args.command == "link":
        print(build_chat_link(args.phone, args.message))
    elif args.command == "stats":
        counts = analyze_exported_chat(args.file.read_text(encoding="utf-8"))
        total = sum(counts.values())
        print(f"Total parsed messages: {total}")
        for sender, count in counts.most_common():
            print(f"  {sender}: {count}")


if __name__ == "__main__":
    main()
