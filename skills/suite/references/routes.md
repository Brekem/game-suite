# Which skill, in what order

Say it in the owner's words, find the row, open the first skill. Add the next one only if it is needed.

| What the owner says | First | Then | Proof that it is solved |
|---|---|---|---|
| "Take it to the next version" / "hazla más pro" | `aaa-audit` + `slop-audit` | the skill of gap 1 | The scorecard moves, with evidence |
| "There is a bug" / "me quedé atascado" | section 3 of `suite` | `polish` | The same case, repeated, no longer fails |
| "It looks generic" / "se ve plano" | `art-direction` | `visual-fidelity` | Same cameras, before and after |
| "It looks made by AI" | `slop-audit` | the skill it names, `ai-disclosure` | The tell is gone in a new capture |
| "It stutters" / "va lento" | `perf-pass` | `performance` | Same route, same settings: average, 1% low, worst frame |
| "The enemies are dumb" | `enemy-ai` | `animation`, `game-feel` | Shots, hits and seconds stuck, counted in the real game |
| "It has no punch" / "se siente flojo" | `game-feel` | `audio`, `animation` | Before and after clip, and the owner plays it |
| "The menus are ugly or old" | `game-ui-craft` | `ux-accessibility` | Every screen opened **and closed**, with each input device |
| "The world is dead" | `living-world` | `audio` | Ten minutes standing still: what happens? |
| "They all talk the same" | `writing-voice` | `audio-voice` | Cover the names: who is talking? |
| "Going in and out is boring" | `game-feel` | `cinematics`, `production-bar` | Seconds of waiting, counted |
| "What else can we add?" | `features-researcher` | `premortem` | Sources, cost and risk. The owner chooses |
| "Is it ready?" | `polish` | `respect-player`, `verificar` | The checklist, with what was not checked |
| "I want to publish it" | `ai-disclosure` | `store-page` | The owner confirms and publishes |
| "Is this plan good?" | `abogado-del-diablo` | `premortem` | The three risks and what is done with each |
| "Which one do we choose?" | `decidir` | | One recommendation with its reason |
| "Are you sure?" | `mantener-o-cambiar` | `verificar` | Check again with a tool, not from memory |
| "Don't waste my credits" | `razonable` | | Fewer rounds, shorter tests, a limit |

## A normal round, start to end
*"I get stuck in the door when the enemies are there, and the hunger bar stays on when I get home."*
1. Two bugs, two causes until proven otherwise. Done = both cases repeated without failing.
2. Reproduce each one in the real game and film it. Look for the state left behind, not the symptom.
3. The bar: a second outing started while the exit scene was running. The door: a raised edge stopped the player and the door
   closed on them.
4. Fix each cause. Then ask: what other door, what other exit has the same problem? Fix the family.
5. Somebody has a saved game already stuck: the new version has to get them out by itself.
6. Repeat the same case, both ways out, with enemies. Then all the tests.
7. Report: what was happening, what is fixed and how it was seen, what is left. Stop there.
