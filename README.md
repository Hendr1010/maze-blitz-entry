# 64-Maze Blitz: Fastest Python Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Hendr1010/maze-blitz-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Hendr1010/maze-blitz-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the make.fun bounty
`u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`.

`main.py` (Python 3.13, standard library only) reads a batch of mazes
from `/input/<id>.in` and writes one shortest-path distance per maze
to `/output/<id>.out`: the minimum number of 4-directional steps from
`S` to `E`, or `-1` if unreachable. It reads and writes files, never
stdin/stdout, as the grading requires.

How it is fast: a bidirectional breadth-first search over a flat
grid padded with walls, so no bounds checks are needed. The grid
bytearray doubles as the visited-state map (wall / open / seen from
`S` / seen from `E`), so each neighbour costs a single lookup and
the distance list is read only on the rare meeting neighbour. The
two sides expand level by level, keeping their depths within one of
each other and expanding the smaller frontier on a tie, so the first
level that meets the other side holds the shortest path. Unreachable
mazes where one end sits in a small walled pocket stop after only
that pocket's depth instead of flooding the whole grid.

Verified locally against all three public examples (ex1-brief,
ex2-edges, p1-practice — byte-identical to the reference outputs)
and against a brute-force BFS on 500 random batches.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=silver-panda-77&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)</sub>
