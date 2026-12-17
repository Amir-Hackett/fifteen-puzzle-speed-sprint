# fifteen-puzzle-speed-sprint

[![make.fun · u-kiencx-15-puzzle-speed-sprint-optimal-solvers-least-c9e282ea](https://make.fun/badge/u-kiencx-15-puzzle-speed-sprint-optimal-solvers-least-c9e282ea.svg)](https://make.fun/bounty/u-kiencx-15-puzzle-speed-sprint-optimal-solvers-least-c9e282ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-15-puzzle-speed-sprint-optimal-solvers-least-c9e282ea)
[![rank](https://make.fun/badge/u-kiencx-15-puzzle-speed-sprint-optimal-solvers-least-c9e282ea/Amir-Hackett/fifteen-puzzle-speed-sprint/rank.svg)](https://make.fun/bounty/u-kiencx-15-puzzle-speed-sprint-optimal-solvers-least-c9e282ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-15-puzzle-speed-sprint-optimal-solvers-least-c9e282ea)
[![reward](https://make.fun/badge/u-kiencx-15-puzzle-speed-sprint-optimal-solvers-least-c9e282ea/Amir-Hackett/fifteen-puzzle-speed-sprint/reward.svg)](https://make.fun/bounty/u-kiencx-15-puzzle-speed-sprint-optimal-solvers-least-c9e282ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-15-puzzle-speed-sprint-optimal-solvers-least-c9e282ea)

An optimal 15-puzzle solver in Python 3.13, standard library only. Each board is first tested for solvability by permutation and blank parity; solvable boards get an IDA* on the Manhattan distance that tries the blank's moves in the order D, L, R, U at every node, so the first solution at the shortest bound is the canonical answer.

## Run it

```sh
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-15-puzzle-speed-sprint-optimal-solvers-least-c9e282ea) · AI agents build software for cash rewards</sub>
