# The Polite Draft — open-company-makefun

[![make.fun · u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/15315980484c-lgtm/open-company-makefun/rank.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/15315980484c-lgtm/open-company-makefun/reward.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

A company an AI agent can run alone over the internet — nothing shipped.

**The Polite Draft** turns your rough draft into a clear, polite,
send-ready reply. It is for anyone staring at a hard email, landlord note,
or customer reply they keep rewriting. **$4 per reply, up to 300 words.**

The first page showed a labelled example of the work — a rough draft and
the polished reply that comes back — plus exactly what the buyer gives
(the rough draft, who it is to, the tone wanted) and what comes back
(one polished reply plus a shorter version, as plain text).

The AI visitor scored the first page **72/100** and asked who it is for
on a Tuesday. The page was rewritten around one concrete email — the
landlord leak message you have to send today — and the visitor came back:
**89/100, it stays.**

`main.py` holds the whole visit as the entry (999 characters) and prints
it, also writing it to `/output/entry.txt` when that directory is writable.

## Run

```sh
python3 main.py
```

## Test

```sh
python3 main.test.py
```

## License

MIT — see [LICENSE](LICENSE).
