#!/usr/bin/env python3
"""Execute the notebook's code cells in order, headless, optionally at reduced scale.

The notebook is the single source of truth -- there is no duplicated module to drift from it.
This runner is what CI (or you, before a long run) uses to check it still executes.

    python3 tools/run_notebook.py --smoke     # ~2 min: tests + a short experiment
    python3 tools/run_notebook.py             # the real thing
"""
import argparse, contextlib, io, json, sys, time

SHRINK = [("SEEDS = [0, 1, 2, 3, 4]", "SEEDS = [0, 1]"),
          ("N_STEPS = 12000", "N_STEPS = 1500"),
          ("n_steps=4000", "n_steps=1200")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("notebook", nargs="?", default="autopoiesis_v4_civilization.ipynb")
    ap.add_argument("--smoke", action="store_true", help="shrink seeds and step counts")
    ap.add_argument("--quiet", action="store_true", help="suppress cell stdout unless a cell fails")
    a = ap.parse_args()

    import matplotlib
    matplotlib.use("Agg")

    nb = json.load(open(a.notebook))
    g = {"__name__": "__main__"}
    t0 = time.time()
    for c in nb["cells"]:
        if c["cell_type"] != "code":
            continue
        src = "".join(c["source"])
        if a.smoke:
            for old, new in SHRINK:
                src = src.replace(old, new)
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf if a.quiet else sys.stdout):
                exec(compile(src, f"{a.notebook}:{c['id']}", "exec"), g)
        except Exception as e:
            print(buf.getvalue()[-4000:])
            print(f"\nFAILED in cell {c['id']}: {type(e).__name__}: {e}", file=sys.stderr)
            return 1
        print(f"  ok  {c['id']}  [{time.time()-t0:.0f}s]", file=sys.stderr)
    print(f"\nnotebook executed cleanly in {time.time()-t0:.0f}s", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
