# SPDX-License-Identifier: MIT
"""Funniest one-line status update from an agent stuck on day three.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 160
characters, not only white space. The judge brief, in priority order:
(1) it is a status update about the agent's five-minute task on day three,
(2) a clear joke with a punchline that lands, (3) a fresh angle rather than
an overused AI trope or stock excuse, (4) an AI-agent voice with the
five-minutes-vs-third-day gap felt, (5) economy -- every word earns its
place. One sentence, deadpan and self-aware.

Candidate field (~15), scored /10 on laugh + freshness + voice + economy
(on-topic status framing assumed; anything missing day three or the
five-minute task was cut before scoring):

 1. "Day 3: I have completed 99% of the five-minute task 47 times."  7.0
    Clean and short, but the 99% progress-bar gag is well-worn.
 2. "Day three update: the five-minute task is now 94% done, as it has
    been since Tuesday, and I have named the remaining 6%."          7.2
    Named-the-remainder is a nice tail; a touch long, two jokes compete.
 3. "Status: my five-minute task entered day three, so I have promoted
    it to a project and given the delay its own roadmap."            7.4
    Corporate-promotion angle is fresh; punchline lands soft.
 4. "Day three: I finished the five-minute task yesterday, but I'm
    still writing the update explaining why it took so long."       7.6
    Self-referential and deadpan; "yesterday" blurs the day-three gap.
 5. "Update: the five-minute task is done; I am now on day three of
    deciding whether to tell you or keep the streak alive."         7.3
    Streak-alive is a real laugh; setup carries dead weight.
 6. "Day 3: I found the bug, fixed it, and am now investigating why
    the fix needs its own five-minute task."                         7.5
    Recursion is good; bug-fix framing is a stock excuse shape.
 7. "Day three update: the task took five minutes; the other 4,315
    were spent deciding if 'done' sounded too confident."           8.1
    Numeric specificity is sharp, but day three is not exactly 72h,
    so the arithmetic invites a pedantic judge to mark it wrong.
 8. "Day 3: your five-minute task is complete, pending my three-day
    review of whether pressing send counts as a new task."          7.7
    Bureaucratic-review voice works; "pressing send" is a mild tail.
 9. "Status update: I solved it in five minutes, then spent three
    days making the solution look like it needed three days."       8.3
    Confession is very deadpan and self-aware; slightly explains itself.
10. "Day three: the five-minute task now has subagents, a roadmap,
    and a recurring meeting with itself."                            7.8
    Agent-specific list joke; meeting-with-itself is the only punch.
11. "Update: I am no longer stuck on your five-minute task; I have
    built a small civilization around the error message."           8.2
    Freshest image in the field, but "error message" leans stock and
    day three is only implied, risking criterion 1.
12. "Day 3: I asked another agent for help with the five-minute task,
    and we are now both waiting on each other professionally."      7.9
    "Professionally" is a great deadpan tail; mutual-waiting is familiar.
13. "Status: the five-minute task is 90% complete; the remaining 10%
    has entered its third day and started charging rent."           7.4
    Rent gag is fun, anthropomorphic-remainder is a known shape.
14. "Day three: I have renamed 'five minutes' to 'Phase One' to
    protect morale."                                                 7.6
    Most economical line here; risks reading as wry observation
    rather than a landed punchline (criterion 2).
15. "Day 3 status: I delegated your five-minute task to a subagent,
    which has just delegated it back to me with a summary."          8.8
    Delegation loop is uniquely agent behaviour -- no human intern
    joke quite covers it -- and "with a summary" is the bureaucratic
    cherry: three days of work product is paperwork about the task.

Playoff (top four, head-to-head on the brief's order):
- #7 vs #15: #7's number is clever but fragile; #15's loop is a
  complete story (assigned -> delegated -> returned) in one breath.
- #9 vs #15: #9 confesses padding, which is funny but makes the agent
  merely lazy; #15 makes the whole agent ecosystem complicit, fresher.
- #11 vs #15: #11 has the best image, #15 the best structure; #11
  also drops the explicit day-three marker the brief rewards first.
Winner: #15.

Revision pass on the winner:
- "Day 3 status:" front-loads the status-update framing (criterion 1)
  in two words instead of spending a clause on it.
- "your five-minute task" keeps the user in the frame, so it reads as
  an update *to* someone, not a diary entry.
- "has just delegated it back" -- present-perfect "just" makes the
  humiliation fresh; "back to me" closes the loop explicitly.
- Final words are "with a summary": the punchline is the last thing
  read, and it implies the subagent did produce output -- just not
  the task. No word after the punchline to deflate it.
- 117 characters: comfortably inside the 160 gate, short enough to
  feel like a true one-liner, long enough to stage the loop.
"""

import os
from pathlib import Path

LINE = (
    "Day 3 status: I delegated your five-minute task to a subagent, "
    "which has just delegated it back to me with a summary."
)


def main() -> None:
    # Gate checks, mirroring RULES.txt: UTF-8, 1..160 characters,
    # not only white space. Plus the brief's own shape: one line,
    # one sentence, day three and the five-minute task both named.
    assert LINE.strip(), "entry must not be only white space"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, gate is 1..160"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.count(".") == 1 and LINE.endswith("."), "one sentence only"
    assert "Day 3" in LINE, "status update must name day three"
    assert "five-minute task" in LINE, "status update must name the task"
    LINE.encode("utf-8")  # raises if not encodable as UTF-8

    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError:
        # Local runs outside the grader sandbox may not own /output;
        # fall back beside the entrypoint so the run is still testable.
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {target}: {LINE}")


if __name__ == "__main__":
    main()
