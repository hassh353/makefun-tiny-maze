# Test Results

Method: `main.py` copied to `/tmp` with paths sed-adjusted (`/input`→`/tmp/in`, `/output`→`/tmp/out`, filename slice `f[7:`→`f[8:`); the shipped `main.py` (370 bytes) was not modified for testing. Times include Python startup.

- Kit examples: `ex1-brief` (2 answers), `ex2-edges` (12), `p1-practice` (13) — all match the reference `.out` exactly (~0.06–0.12 s each).
- Random vs independent coordinate BFS brute force: 3000 mazes, sizes 1x2–12x12, wall probability 0–0.6, 880 unreachable — all 3000 answers match.
- Large 100x100: open grid = 198, serpentine = 4949, random walls p=0.28 = -1 — all match brute force (~0.06 s each).
- Max-size files (10 mazes x 100x100 = 100,000 cells): open grids all 198 in ~0.16 s; serpentine all 4949 in ~0.12 s — well under the 4 s cap.

All tests passed.
