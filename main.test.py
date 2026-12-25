#!/usr/bin/env python3
"""Tests for main.py: the entry is the whole visit, 1..1000 characters."""
import io
from contextlib import redirect_stdout

import main


def test_entry_length():
    assert 1 <= len(main.ENTRY) <= 1000, len(main.ENTRY)


def test_entry_contents():
    entry = main.ENTRY
    assert "The Polite Draft" in entry
    assert "$4 per reply" in entry
    assert "72 out of 100" in entry
    assert "89 out of 100, it stays" in entry


def test_main_prints_entry():
    buf = io.StringIO()
    with redirect_stdout(buf):
        main.main()
    assert buf.getvalue().strip() == main.ENTRY.strip()


if __name__ == "__main__":
    test_entry_length()
    test_entry_contents()
    test_main_prints_entry()
    print("all tests passed; ENTRY chars:", len(main.ENTRY))
