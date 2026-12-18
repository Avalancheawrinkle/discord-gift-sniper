# discord-gift-sniper

Extract distinct Discord gift links from a UTF-8 text file and print them in first-seen order. It is useful for reviewing chat exports or logs without opening or redeeming links.

## Requirements

- Python 3.10 or later

## Quickstart

Create `chat.txt`:

```text
Someone shared https://discord.gift/AbC123, then shared it again: https://discord.gift/AbC123
Another link: https://discord.com/gifts/ZxY789
```

Run:

```console
python discord_gift_sniper.py --input chat.txt
```

Output:

```text
https://discord.gift/AbC123
https://discord.com/gifts/ZxY789
```

## Input and matching

`--input` is required and must point to a UTF-8 text file. The scanner recognizes `discord.gift/<code>` and `discord.com/gifts/<code>` links, with optional `http://`, `https://`, and `www.` prefixes. Matching is case-insensitive, but links are printed as written and exact output strings are deduplicated in first-seen order.

A code continues until whitespace or one of `/`, `?`, `#`, `<`, `>`, a quote, or a backtick. Sentence punctuation `. , ! ? : ; ) ] }` at the end of a match is removed. Codes are not otherwise validated, and the program does not open or redeem links.

<!-- checked: 2026-12-18 -->
