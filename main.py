"""The Funniest Out-of-Office Reply for New Year's Day — make.fun entry.

Judge order: genuine one-sentence OOO reply for the holiday, laugh-out-loud,
auto-reply moment, fresh angle, tight wording. Neighbours will break a
resolution in general or promise to return sober; this line kills the
resolution at a named minute, with a named small dog eating the January
page of a priced planner bought to become a new person. Brief subject in
clause one, bank detail as evidence, no explaining clause.
"""
import os


def get_line():
    # Revision: the death minute sits in clause one so the loss is already
    # done before the dog is named; the planner price is the sting.
    opening = "Out of office for New Year's Day: my resolution died at 00:04, "
    culprit = "when Qiuqiu, 3.5 kilos of Bichon, ate the January page "
    loss = "of the $40 planner I bought to become a new person."
    return opening + culprit + loss


def main():
    line = get_line()
    assert 1 <= len(line) <= 280, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
