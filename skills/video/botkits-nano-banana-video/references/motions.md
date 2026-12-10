# Motions: the vocabulary for moving the pieces

Every entry in `scene.json` `"moves"` is one motion on one layer:

```json
{"layer": "popcorn", "move": "jump", "t": 7.6, "dur": 0.7, "amount": 140, "anchor": "bottom"}
```

- `t` start (s), `dur` length (s, default 0.6), `amount` strength (default per move below).
- `anchor`: the point the piece scales and turns about: `bottom` (default, it stands on the table), `center`, `top`.
- Moves on the same layer add up (positions add, scales and brightness multiply), so `float` + `grow` works.
- Distances are in source-image pixels (a 2K 9:16 image is 1530x2720), not output pixels.

| move | what it does | amount (default) | holds after? | use it for |
|---|---|---|---|---|
| `pulse` | quick grow and back | scale 0.06 | no | "pick one" beats, each side in turn |
| `bounce` | squash and stretch that settles | 0.10 | no | a number lands on it |
| `jump` | hops up, squash on take-off and landing | height px 120 | no | the winner, a "yes" |
| `sag` | deflates, slightly wider and lower | 0.05 | yes | the loser |
| `grow` | slow zoom of the piece | 0.12 | yes | the winner after its reveal |
| `shrink` | the reverse | 0.12 | yes | "smaller than you think" |
| `drift` | slow slide | [dx, dy] px [40, 0] | yes | idle life, making room for text |
| `float` | idle bob (`period` s, default 2) | px 10 | no | keeps a still scene breathing |
| `wobble` | rocks side to side, settles | degrees 6 | no | doubt, "wait..." |
| `shake` | fast left-right "no" | px 18 | no | wrong answer |
| `spin` | whole turns | turns 1 | no | a reveal or a flip |
| `tilt` | leans and stays | degrees 8 | yes | pointing at the other piece |
| `pop_in` | appears from nothing with overshoot | - | yes (visible) | bringing in a piece after the hook |
| `pop_out` | shrinks to nothing | - | yes (gone) | eliminating a choice |
| `slide_in` | enters from an offset with overshoot | [dx, dy] px [-600, 0] | yes | first second of the hook |
| `dim` | darkens and stays | 0.45 | yes | the loser while the winner talks |
| `flash` | brightens once | 0.35 | no | the moment of the verdict |

## Sprites (pieces that jump out)

`"sprites"` cuts the biggest separate pieces out of a layer (connected parts of its alpha, up to 6) and throws them
from the top of another layer in a parabola, falling back and fading:

```json
{"from": "kernels", "at": "popcorn", "t": 7.9, "sprite": 1, "dx": -260, "h": 520, "dur": 1.0}
```

Ask the image model for a layer of only the loose bits (popped kernels, crumbs, berries, chips) for this. The source layer is
loaded but never drawn whole unless it is also in `"layers"`.

## Camera

`"camera"` keys: `t`, `cx`, `cy` (0-1 of the image), `zoom` (1 = full width), `par` (parallax, -1 to 1, 70 px at 1),
`focus` (depth 0-1 kept sharp; the rest blurs by `dof`). Between keys the camera eases. Add `"cut": true` to a key to
jump to it. Good moves: push in on the hook (1.0 to 1.12), whip to one piece (zoom 1.6-1.8, focus on its depth),
slow parallax swing while a number fills, pull out at the end.

## Rules of thumb

- One big move per beat, on the piece the voice is talking about. Two pieces moving at once reads as noise.
- Loser: `sag` + `dim`. Winner: `jump` or `bounce`, then `grow` + `float`, plus sprites.
- Keep moves under about 15% of the piece's size, or the cut edge and the filled-in plate behind it show.
- `pop_in` and `slide_in` need the clean plate (bg.jpg) to be really empty where the piece sits.
