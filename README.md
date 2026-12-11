# SpecGameOfLife

Conway's Game of Life in the terminal, written in [Spec](https://github.com/OmniImpact/spec-lang) with its `base:theo` terminal UI toolkit. The board fills the window, wraps at every edge (toroidal), and comes with eight classic patterns, including the Gosper glider gun.

## Features

- B3/S23 rules on a wrapping board that resizes with the terminal, seeded with a random soup at startup.
- Square two-column cells with a bracket cursor; mouse click toggles, drag paints, and the wheel changes speed.
- Bottom control bar (Play/Pause, Step, Clear, Random, Load Pattern, speed) with a live status line: generation, population, speed, selected pattern, run state.
- Patterns: Glider, Lightweight Ship, Pulsar, Pentadecathlon, R-pentomino, Acorn, Diehard, Gosper Gun.

## Controls

| Key | Action |
| --- | --- |
| Space | Play / pause |
| N | Step one generation |
| Arrow keys | Move cursor |
| X | Toggle cell under cursor |
| P | Stamp current pattern at cursor |
| `[` / `]` | Previous / next pattern |
| C / R | Clear / random fill |
| `-` / `+` | Slower / faster (1–66 gen/s) |
| H or ? | Help |
| Q or Ctrl+C | Quit |

Choosing from the **Load Pattern** menu clears the board and centers that pattern.

## Build & Run

Spec is included as a git submodule (`spec-lang/`, pinned to a tested commit). You need `clang`; see Spec's [DEPENDENCIES.md](https://github.com/OmniImpact/spec-lang/blob/main/DEPENDENCIES.md).

```bash
git clone --recursive https://github.com/HTMLlama/SpecGameOfLife.git
cd SpecGameOfLife

# One-time: bootstrap the Spec compiler and build its build/test tools
spec-lang/bootstrap.sh
spec-lang/bin/spec --quiet -i spec-lang/utilities/specbuild/src/SpecBuild.spec -s spec-lang/utilities/specbuild/src -s spec-lang/stdlib/src -s spec-lang/compiler/src -s spec-lang/plugins/specobj/src -s spec-lang/tooling/src -o spec-lang/bin/specbuild
spec-lang/bin/specbuild spec-lang/utilities/specunit/specunit.json

# Build and play
spec-lang/bin/specbuild theolife.json --release
bin/theolife

# Run the tests
spec-lang/bin/specunit -s spec-lang/bin/spec -t tests
```

## Project Layout

```
src/
  TheoLife.spec              entry point
  model/                     LifeBoard (rules, wrap, stamping), Pattern, PatternLibrary
  util/LifeStrings.spec      labels, colors, speeds, help text
  vm/LifeViewModel.spec      play/pause timing, cursor, speed, shortcuts
  view/                      LifeFrame, BoardCanvas, HelpDialog
tests/TestTheoLife.spec      rules, patterns, controls, and headless rendering
```

## License

[MIT](LICENSE) © 2026 Andrew Hughes. The `spec-lang/` submodule is a separate project under its own license (Apache 2.0 at the pinned commit).
