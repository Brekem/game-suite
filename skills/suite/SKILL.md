---
name: suite
description: Run a game project from request to finished version with every skill in this package working as one team - understand the request, set a limit, audit, fix the weakest thing first, prove it in the real game, attack the result, stop when it is good and leave the next ideas written down. Use when asked to take a game to the next version, "make it AAA", "hazla más pro", "sigue hasta terminar", "arregla lo que veas", "what is missing", or when a task needs more than one skill of this package. For one narrow task, use only that skill.
---

# Suite

Thirty skills are useless if all of them speak at once. This one decides **who enters, when, and who has the last word**.
Answer in the language and tone the owner uses.

| Group | Job | Skills |
|---|---|---|
| **Judgment** | Decides, checks and stops | `razonable`, `decidir`, `mantener-o-cambiar`, `verificar`, `premortem`, `abogado-del-diablo`, `sugerir` |
| **Quality** | Raises the game | `aaa-audit`, `production-bar`, `game-feel`, `animation`, `enemy-ai`, `living-world`, `visual-fidelity`, `audio`, `cinematics`, `ux-accessibility`, `performance`, `multiplayer`, `polish`, `features-researcher` |
| **Care** | Makes it look made by people | `slop-audit`, `art-direction`, `game-ui-craft`, `writing-voice`, `audio-voice`, `perf-pass`, `respect-player`, `store-page`, `ai-disclosure` |

Judgment is always on. From the other two groups open only what the task needs, usually one to three skills.

## 0. What kind of message is it?
- **A question** gets an answer, not a change. Read, answer, wait.
- **An idea or a plan** gets an honest opinion first. If there is a better way, say so once, with the reason.
- **A bug** goes straight to section 3: reproduce it before touching anything.
- **An order** ("do it", "dale", "arréglalo") starts the work. Do not ask again for what was already approved.
- **"Stop"** stops now. Say in what state everything was left.
- A message in the middle of the work changes the plan: fold it in, do not lose the original request.

## 1. Before touching anything
1. Read the project's own rules, plan and notes. **They win over this package.**
2. `razonable`: what does "done" look like, and what is the limit (time, usage, attempts)? One line each.
3. `decidir`: what is technical and reversible, you decide. What costs money, publishes, sends, deletes for good, downloads or
   creates accounts belongs to the owner, always.
4. If it cannot be undone or takes days: `premortem`, and a saved copy or commit to come back to.
5. Copy `templates/worklog.md` for anything longer than an hour, so another session can continue.

## 2. Find the weakest thing
Skip this when the owner already said what to fix.
- Whole game or "make it better": `aaa-audit` for level, `slop-audit` for what looks generic. Collect the evidence once and use it
  for both. **Keep the two scales apart**; do not convert or add them.
- One area: go to `references/routes.md` and open the skill of that area.
- New game: `production-bar` before any art.
Order the list by what the player meets first. Start with number one without waiting for another round.

## 3. The work loop
1. **See it fail.** Reproduce the bug or capture the "before": photo, film, number, test. If it cannot be reproduced, say so and
   look for more evidence instead of guessing.
2. **Find the cause**, not the place where it shows. Ask what else has the same cause.
3. **`mantener-o-cambiar`:** what works stays. Smallest change that fixes the cause.
4. Apply the skill for that area. Batch changes that do not touch each other; build and test once.
5. **See it work in the same case that failed**, in the real game and not only in a test. Then add the test that would have caught it.
6. Save: commit, backup and notes the way the project does it.
7. Two attempts with no progress: change the approach. Do not try a third time harder.

## 4. Before saying "done"
- `verificar`: go through the request point by point. Each one is *checked*, *probable* or *not checked*.
- `abogado-del-diablo`: a short round for small things, full rounds for what ships or cannot be undone.
- One fresh pair of eyes when something important ships (`references/reviewers.md`): `aaa-critic` for how it feels and looks,
  `skeptical-reviewer` for what reads as generic or AI-made, `critico` for facts, logic, promises and risk. **Pick the one that fits**;
  use all three only for a release.
- Fix only the objections that are valid and have a better alternative.

## 5. Stop
- It meets the bar and does what was asked: say **finished** and deliver. "It could be better" is always true and is not a reason.
- Do not chain improvements nobody asked for. Write them down in order for the next round.
- After a finished version, not after each task: `sugerir` for the project, `features-researcher` for the game. The owner chooses.
- If the owner asked for non-stop work, each thing they asked for is a round: finish one, save it, take the next, up to the limit.

## 6. How to report
First what is true now, in one line. Then what was checked and how. Then what was **not** checked. Then the one decision that
belongs to the owner, if there is one. Short, in plain words, no internal names, no praise for your own work.

## When two skills disagree
| Conflict | Who wins |
|---|---|
| The project's rules against this package | The project |
| The owner's explicit request against a skill | The owner. Say the risk once |
| "Raise the bar" against "it is good enough" | The definition of done from section 1 |
| New feature against a weak base | Suggest it, but the base is fixed first and nothing ships half done |
| Prettier against smoother | Smoother: the 1% low reaches the target and stays within 20% of the average. What is left over pays for visuals |
| Two reviewers say opposite things | The one with evidence. With none, nothing changes |
| `performance` or `perf-pass`? | `performance` for budgets and planning, `perf-pass` to hunt what is slow today. Same target |
| `ux-accessibility` or `respect-player`? | The first to design, the second to check |
| `audio` or `audio-voice`? | The first to build the sound, the second to judge if it feels generic |
| `visual-fidelity` or `art-direction`? | `art-direction` decides the look, `visual-fidelity` executes it |

## Never
- Say "fixed" without the proof next to it.
- Touch the player's saved games, or other people's work in progress, to test something.
- Hide the use of AI, or word it so that nobody notices.
- Copy content from another game. Techniques yes; characters, maps, names and look, no.
- Promise that the game "is AAA" or that it will sell.
