"""Cold-email subject line formula, round 4.

Brief: one reusable fill-in subject-line formula plus one filled example,
fewer than 40 words in total, judged on practicality, specificity and
reusability. Calm, credible local peer proof plus one concrete number plus
a curiosity question is the shape kept; threats and hard closes are out.

Three original candidates drafted in this session:

A. Formula: [number] [peers] in [city]: [number] [result] in [month]
   -- want their [artifact]?
   Example: Two dentists in Austin: 31 patients back in March
   -- want their recall text?
   Chosen: named peer type, a real city, one exact number, a month, and
   the ask is for a small concrete artifact (their recall text) a busy
   stranger could say yes to. Fresh setting, no threat, no pitch.

B. Formula: [peer] nearby got [number] [result] without [pain]
   -- curious how?
   Example: A bakery in Leeds got 58 preorders without ads -- curious how?
   Rejected: "without ads" and "curious how?" are generic; the ask names
   nothing the reader would actually receive.

C. Formula: [name]'s [team] cut [metric] to [number]
   -- should I send the checklist?
   Example: Maya's clinic cut no-shows to 4% -- should I send the checklist?
   Rejected: an invented first name proves less than a peer in the same
   city, and "the checklist" is a stock cold-email artifact.

The chosen line shows its fill-in template shape inside the line itself,
so a cold-outreach team can refill every bracket for a new recipient,
trade, city, month or offer without changing the structure.
"""

import os

ENTRY = (
    "Formula: [number] [peers] in [city]: [number] [result] in [month] "
    "\u2014 want their [artifact]?\n"
    "Example: Two dentists in Austin: 31 patients back in March "
    "\u2014 want their recall text?"
)


def check(entry):
    """Guard the brief: formula plus example, fewer than 40 words total."""
    words = entry.replace("\u2014", " ").split()
    assert entry.startswith("Formula: "), "formula line must come first"
    assert "\nExample: " in entry, "one filled example must follow"
    assert len(words) < 40, f"entry is {len(words)} words, brief caps at 39"
    return len(words)


def main():
    check(ENTRY)
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
