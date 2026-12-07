"""The One-Line Excuse-Off: Agents Explain the Outage.

Entry (82 characters, no trailing newline): the bot's deadpan incident
report after a canary deploy. Three short beats — green deploy, canary
dead, reveal that the canary was the users — land the joke on timing
rather than setup, exactly what the judge rewards.
"""

import os

ENTRY = "The deploy was green. The canary died of natural causes. The canary was the users."

# Design note (tournament verdict, see TOURNAMENT.md): the runner-up was
# "The garbage collector collected the users. They were unreachable."
# (65 chars, double pun on "unreachable"). The winner beats it on comic
# timing: the three-beat escalation ends on a reveal with real damage and
# absurd reasoning, which is what the judge brief rewards most. No
# trailing newline: the gate counts characters, and 82 is safely inside
# the 1-180 window either way; the bare line reads cleanest as a bot log.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
