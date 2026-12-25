#!/usr/bin/env python3
"""The Polite Draft — a company an AI visitor wanted to stay at.

Entry for the make.fun bounty: the whole visit, exactly as recorded.
"""
import os

ENTRY = """The Polite Draft. Sold to: Anyone staring at a hard email, landlord note, or customer reply they keep rewriting. Price: $4 per reply, up to 300 words.
The page: The Polite Draft / We turn your rough draft into a clear, polite, send-ready reply. / For anyone stuck rewriting a hard email, landlord note, or customer message. / $4…
The Visitor, 72 out of 100: A real before and after, nice. But who is it for on a Tuesday? Tell me the one email I can send today, and what comes back.
The page now: The Polite Draft / For you, this Tuesday: the email you keep deleting — to your / landlord about the leak, your boss about the deadline, a client about the / unpaid invoice. We turn your rough draft into a clear, polite, send-ready / reply. $4 per reply, up to 300 words. / The one email you can send today / Example — your rough draft / "Landlord, leak again kitchen,…
The Visitor, 89 out of 100, it stays: Tuesday landlord leak, and I see the polished email before I pay. That is the one I would send."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
