# Game Suite

Thirty skills for making games, and one that makes them work as a team. Ask for the result; `suite` decides which skill enters, in
what order, how it is proven and when to stop.

**Start here:** "Use suite and take this game to the next version." You can also call any skill alone.

## Judgment: decides, checks and stops (written in Spanish; the agent answers in your language)
| Skill | What it does |
|---|---|
| `razonable` | Sets a limit, takes the shortest test and knows when a version is finished |
| `decidir` | Decides what is technical and reversible, asks what belongs to you |
| `mantener-o-cambiar` | What is right is not changed unless something better replaces it |
| `verificar` | Proves things with tests and sources, and says what was not checked |
| `premortem` | Before something hard to undo: imagines it failed and looks for why |
| `abogado-del-diablo` | Attacks the work in rounds and fixes only what has a better alternative |
| `sugerir` | Proposes improvements with sources, cost and risk; you choose |

## Quality: raises the game
| Skill | What it does |
|---|---|
| `aaa-audit` | Scores 13 pillars with evidence and finds the weakest |
| `production-bar` | Pillars, scope, budgets and the vertical slice |
| `game-feel` | Controls, camera, impact |
| `animation` | Locomotion, IK, hit reactions |
| `enemy-ai` | Perception, roles, telegraphs, not getting stuck |
| `living-world` | Schedules, reactions, systemic world |
| `visual-fidelity` | Lighting, materials, LOD |
| `audio` | Layered sound, information, mix |
| `cinematics` | Shots, performance, transitions |
| `ux-accessibility` | Menus, onboarding, options |
| `performance` | Frame budgets and 1% lows |
| `multiplayer` | Server authority, prediction, load |
| `polish` | The last 10%: seams, saves, bugs |
| `features-researcher` | New ideas with sources |

## Care: made by people
| Skill | What it does |
|---|---|
| `slop-audit` | Finds what players read as generic or AI-made |
| `art-direction` | One look, on purpose |
| `game-ui-craft` | Interface that belongs to the world |
| `writing-voice` | Characters and text that do not sound generated, with a linter |
| `audio-voice` | Voices and music that do not sound stock |
| `perf-pass` | Finds and fixes stutter |
| `respect-player` | Skips, saves, options, no wasted time |
| `store-page` | A page that shows the real game |
| `ai-disclosure` | An honest AI-use statement |

And `suite`, the one that coordinates. Reviewers: `aaa-critic`, `skeptical-reviewer`, `critico`. Commands: `/build-aaa`, `/devil`,
`/disclosure`.

## Good to know
- **Do not install it next to AAA, Handcrafted or Pensamiento Critico**: these are the same skills and would appear twice.
- It cannot play your game or feel the controls. It works from captures, logs, tests and what you tell it after playing.
- It asks you before anything that costs money, publishes, downloads or deletes for good.
- It does not promise an AAA game. It says where yours is and what raises it.
- `python tools/check_suite.py` checks that everything fits together. The text linter needs Python 3; nothing else does.
- Written with the help of AI tools, while making a real game. License: MIT.
