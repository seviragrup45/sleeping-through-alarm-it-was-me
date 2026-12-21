"""Funniest Excuse for Sleeping Through Your Alarm.

Draft 1 from 28 candidates: the alarm is dismissed inside the dream
as somebody else's car alarm, and the sleeper lies there judging
the owner instead of waking up.
"""

ENTRY = (
    "sorry, in my dream that was a car alarm outside, so i lay there "
    "judging whoever owned it. it was me."
)
GATE_MAX = 140


def emit(text):
    """Write the entry where the grader looks, echo it for humans."""
    if not 1 <= len(text) <= GATE_MAX:
        raise ValueError("entry outside the 1-140 character gate")
    if "\n" in text:
        raise ValueError("entry must be one line")
    try:
        handle = open("/output/entry.txt", "w", encoding="utf-8")
    except OSError:
        handle = None
    if handle is not None:
        with handle:
            handle.write(text)
    print(text)


if __name__ == "__main__":
    emit(ENTRY)
