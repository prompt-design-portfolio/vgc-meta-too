# vgc-meta-too — autopoiesis v4: the civilization world

An alternative route to general intelligence that does not run through a large model trained on a
corpus. The bet is that intelligence is a process a population runs — birth, death, within-life
learning, transmission between individuals, accumulation across generations — rather than a property
of any single mind. Nothing is borrowed: not the learner, not the knowledge, not the values. Agents
get no reward function; their only signal is their own metabolism.

## The notebook

`autopoiesis_v4_civilization.ipynb` is the whole thing and the single source of truth. It carries
three layers in one world:

| layer | status |
|---|---|
| 1 — a learner evolution produced | established in v3.1–3.2, carried over unchanged |
| 2 — transmission (acquiring meaning from a shared record) | **open.** Tested here by the `symbols` arm; the `symbols+fixed` gate says whether any of it is real |
| 3 — accumulation (a ratchet across generations) | first measurable here |

## Where it stands

The record is now observation-only: success depends on choosing the viable branch and on nothing
else, asserted by `test_record_cannot_change_the_odds` (two runs differing only in `social_thresh`
must have identical trajectories). This removed the defect where `symbols+fixed`, which cannot read
anything, climbed as well as `symbols` by collecting a world-granted boost one attempt in four.

**The preconditions currently fail.** Removing that boost took the solo ceiling with it: 43% of
unaided lives now reach 2+ rungs and unaided agents reach the bottom of the tree, so "no individual
could have worked this out alone" is not true in this configuration. Sweeps of `wrong_cost_mult`
(4/10/25/60) and `branches` (4/8/16) are recorded in the notebook; none passes.

The reason is structural rather than a tuning miss: a reader advances at `p_disc` and a blind agent
at `p_disc / branches`, and that ratio is `branches` regardless of every other parameter. Making it
large enough to block blind climbing pushes the population onto the injection floor. One bit per
rung cannot give both an informational record and a solo ceiling. Resolving it is a design decision.

Do not read the depth numbers as culture, and do not read them as a ratchet either until the
preconditions cell passes.

## Running it

```bash
pip install numpy matplotlib
python3 tools/run_notebook.py --smoke     # ~2 min: tests + a short experiment
python3 tools/run_notebook.py             # full run, ~25 min for 7 conditions x 5 seeds
```

A single 12k-step run takes ~40s. The batched implementation is checked against the per-agent v3.x
math to floating point by `test_forward_and_learn_match_scalar`, and the vectorised observation is
checked against v3.5's own `dirsum` cell by cell.

Results are written to `results/` and the analysis cells reload them, so a kernel restart never
costs a run.
