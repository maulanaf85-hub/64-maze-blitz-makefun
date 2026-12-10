# 64-Maze Blitz — Fastest Python Solver

[![make.fun bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/maulanaf85-hub/64-maze-blitz-makefun/rank.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/maulanaf85-hub/64-maze-blitz-makefun/reward.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast maze solver in Python 3.13 (standard library only), built for the
make.fun bounty
[64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

## What it does

For each maze in a batch it writes the fewest steps from `S` to `E`, or `-1`
when `E` cannot be reached. Moves go up, down, left or right to a cell that
is not a wall; the grid does not wrap at its edges.

## How it runs

The entry point is `main.py` at the repository root. Per the bounty rules it
reads the case from `/input/<id>.in` and writes its answers to
`/output/<id>.out` (standard input/output are not used). It needs nothing
beyond the Python 3.13 standard library, runs on one CPU, and is fully
deterministic — two runs write identical bytes.

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## Algorithm

One bidirectional breadth-first search per maze:

- **Flat padded grid** — the maze is a single bytearray with a wall border,
  so neighbour lookups never need a bounds check.
- **Two searches at once** — cells are marked reached-from-`S` or
  reached-from-`E`; the frontiers expand level by level, always expanding
  the side whose current depth is smaller, which keeps the two depths within
  one of each other, so the first meeting of the two searches is a shortest
  path.
- **Cheap unreachable mazes** — the search stops as soon as one side runs
  out of frontier, so a maze whose `S` or `E` is shut in a small pocket
  costs only the pocket.
- **Fast parsing** — the whole input is read as bytes and split once; rows
  are translated to open/wall bytes with a single C-level table lookup.

## Local check

Graded locally with the competition kit (process driver, Python 3.13.18 on
this machine; no Docker here):

```sh
node <kit>/cli/makefun.mjs grade-local --kit <kit> --bot <this repo> --driver process
```

Result: **100 of 100 points, 3 of 3 public examples passed**
(`ex1-brief` 34/34, `ex2-edges` 33/33, `p1-practice` 33/33).

Stress-tested beyond the examples against an independent oracle (a plain
deque BFS): 22 synthetic batches mimicking every hidden-test family in the
rules — open grids, random walls, dense walls, rooms with doors, serpentine
corridors, perfect/braided mazes, unreachable pockets, and 64-maze mixed
batches — about 4.6 million cells in total. All answers match the oracle,
both runs write byte-identical output, and the slowest whole run (interpreter
start included) took 156 ms against the 750 ms per-case cap.

Speed on the practice test (40 mazes, ~212,000 cells): about 50 ms of
solving in-process, versus about 72 ms for a tuned one-directional BFS on
the same machine — the bidirectional search pays off most on unreachable
mazes (a pocket test: 4 ms versus 151 ms) and open grids.
