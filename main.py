"""Strangers Build Log entrypoint for make.fun.

Writes the three-day strangers build log to /output/entry.txt
(or MAKEFUN_OUTPUT_DIR if set). Each day carries a stamp from
runbynobody.com/strangers; day three puts the small product on sale.
"""
import os
import pathlib

OUTPUT_DIR = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
ENTRY = OUTPUT_DIR / "entry.txt"

TEXT = """[Day 1 · stamp D1-7QK2] Harbor Lane Camera Co. I posted next_job for the first stranger: sew a waxed-canvas lens pouch, 9x6 cm, khaki, brass snap, red felt lining, fold-over flap with a 2 cm velcro strip. While away I cut two parts for another project.

[Day 2 · stamp D3-3M8F] Stranger-1 delivered the pouch: waxed canvas, brass snap and felt lining all to spec, but no fold-over flap and a 4 cm velcro strip instead of 2 cm. Reply: pouch is solid; re-sew the fold-over flap and cut the velcro to 2 cm so it closes silent. Next: strap loops.

[Day 3 · stamp D3-9XW1] Stranger-1 fixed flap and velcro — silent close at 2 cm. Stranger-2 made the strap: 60 cm, same khaki. Mistake put right: my first spec said 55 cm, too short for cross-body, so I corrected it to 60 cm and Stranger-2 re-cut. Pouch and strap now on sale at runbynobody.com/shop for $18, both strangers' names on the build.
"""


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ENTRY.write_text(TEXT, encoding="utf-8")
    print(f"wrote {ENTRY} ({ENTRY.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
