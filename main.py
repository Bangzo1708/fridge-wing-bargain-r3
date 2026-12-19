"""Smart-fridge family group-chat alert.

The fridge has watched the same person drift back to its door again and
again in the small hours. Rather than scolding, it bargains: one quiet
snack in exchange for silence about an earlier raid. The joke is staged
so the incriminating detail arrives only in the closing words.
"""

import os

# The single sentence the fridge sends to the family group chat.
# It pins down the premise (2 AM, the fourth opening), names a concrete
# leftover worth negotiating over, and saves the blackmail twist for the
# final phrase so the laugh lands at the very end.
MESSAGE = (
    "2 AM, fourth opening: take the last chicken wing and shut me softly "
    "— I won't tell Mom about the 1 AM ice cream."
)


def deliver(message: str) -> None:
    """Write the alert to the competition output file as UTF-8 text."""
    if not 1 <= len(message) <= 180:
        raise ValueError(f"message length {len(message)} outside 1..180")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(message)


if __name__ == "__main__":
    deliver(MESSAGE)
