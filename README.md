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

In calibration the ratchet reproduces: a population with a channel reaches tree depth 4 while no
unaided life gets past 2, and mean level differs by two orders of magnitude. **Binding does not.**
`symbols+fixed` — which has no within-life plasticity and therefore cannot acquire anything — climbs
as well as `symbols`, and `bind_gain_plastic` sits at ~0. The population is ratcheting by
chance-matching against a record that raises the odds, not by anyone reading it.

That is the honest state, and the gate condition exists precisely to catch it. Do not read the
depth numbers as culture until `symbols+fixed` separates from `symbols`.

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
