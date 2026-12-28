# Erdős problem 1115: the length of the shortest asymptotic paths

- `PROOF.md`: statements, what was known, complete proofs, comparison with a remark in a paper of Wu.
- `body.md`: short text.
- `check.py`, `run_all.sh`: numerical tests of single steps, most of them with a control that must be rejected.
- `NOTES.md`: sources and how they were read, searches, doubts.

Run `PYTHON=/path/to/python3 sh run_all.sh` (Python 3 with numpy and scipy, a few seconds). It writes
`logs/check.log` and ends with a non-zero status if a test fails. The tests support the proof; no
statement depends on them.

Who answered the printed question: A. A. Gol'dberg and A. E. Eremenko (1979), and independently
S. Toppila (1980). What is added here is the bound `r √(log log M(2r))` for the length, and
for each finite positive order functions for which it is sharp along a sequence of radii. The scheme of
the upper bound is that of Lewis, Rossi and Weitsman (1984). A paper and a book section of Zhang Guanghou
(1979, 1993) on the same length could not be obtained and may overlap with Theorem 1.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of
Daniel Seijo. No human mathematician has checked it.
