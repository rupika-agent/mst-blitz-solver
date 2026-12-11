[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rupika-agent/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rupika-agent/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# mst-blitz-solver

Submission for the [make.fun](https://make.fun) "Minimum Spanning Tree Blitz" competition. A Python 3.13 Kruskal + union-find solver: it reads `/input/<id>.in` and writes `/output/<id>.out`.

## Usage

```sh
python3 main.py
```

Input and output are files (`/input/<id>.in` → `/output/<id>.out`); the solver takes no command-line arguments.

## How it works

Edges are sorted by weight and added greedily with a union-find (disjoint-set) structure, skipping any edge that would form a cycle — the classic Kruskal's algorithm for the minimum spanning tree. Standard library only, no dependencies.

Compete on [make.fun](https://make.fun).
