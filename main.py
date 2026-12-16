"""A reusable cold email formula any sales team can copy, fill, and send.

Structure, in the order a rep uses it: subject variants to test, a
personalized opener built on one observed trigger, proof in one line,
exactly one low-friction call to action, an honest opt-out, and a
follow-up that makes saying no easy. Placeholders use {{double_braces}}
so they are impossible to send by accident.
"""

from pathlib import Path

LIMIT = 1000

FORMULA = """SUBJECT (test one):
1. {{first_name}}, quick idea for {{company}}
2. Still wrestling with {{pain_point}}?
3. How {{similar_company}} cut {{metric}} by {{result}}

OPENER:
Hi {{first_name}} — noticed {{trigger: hiring / new site / your post on {{topic}}}} at {{company}}. Teams like yours say {{pain_point}} quietly costs {{hours_or_money}} a week.

EMAIL:
We help {{similar_companies}} {{outcome}} without {{usual_tradeoff}}. {{Customer}} got {{measurable_result}} in {{timeframe}}, no {{long contract / rip-and-replace}}.
I made a 2-minute teardown of how {{company}} could do the same.

CALL TO ACTION (one only):
Reply "send it" and I will share it — no call needed.

{{your_name}}, {{title}}
P.S. Wrong person or bad timing? Reply "no" and I will close the loop.

FOLLOW-UP (3 business days later):
Subject: Re: {{subject}}
{{first_name}}, floating this up once. If {{pain_point}} is not a priority this quarter, say so and I will check back in {{month}}. If it is, reply "send it"."""


def main() -> None:
    assert 1 <= len(FORMULA) <= LIMIT, len(FORMULA)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(FORMULA + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
