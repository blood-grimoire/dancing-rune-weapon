#!/usr/bin/env python3
"""Dancing Rune Weapon — the host.

Runs two weapons on the same stream and compares their dances.

    drw.py concord <ints-file>   Blood Strike vs its shadow twin (this repo's
                                 mirror): the shared spec fields must agree,
                                 and two mirror runs must be identical.
    drw.py run <file> -- <cmd A> -- <cmd B>
                                 the generic dance: pipe the file to both
                                 commands, compare stdout and exit codes.

Concord: exit 0. Discord: exit 1, and the first divergent line is named.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
MIRROR = HERE / "dancing_rune_weapon"
STRIKE = HERE.parent / "blood-strike" / "blood_strike"


def run(cmd, data: bytes):
    p = subprocess.run(cmd, input=data, capture_output=True)
    return p.returncode, p.stdout.decode()


def first_divergence(a: str, b: str) -> str:
    la, lb = a.splitlines(), b.splitlines()
    for i, (x, y) in enumerate(zip(la, lb), 1):
        if x != y:
            return f"line {i}:\n  A: {x}\n  B: {y}"
    if len(la) != len(lb):
        return f"line count: A={len(la)} B={len(lb)}"
    return ""


def fields(line: str) -> dict:
    out = {}
    for tok in line.split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            out[k] = v
    return out


def concord(path: Path) -> int:
    data = path.read_bytes()
    rc_a, out_a = run([str(STRIKE)], data)
    rc_m1, out_m1 = run([str(MIRROR)], data)
    rc_m2, out_m2 = run([str(MIRROR)], data)
    fa, fm = fields(out_a), fields(out_m1)
    shared = ["count", "sum", "min", "max", "mean"]
    diffs = [k for k in shared if fa.get(k) != fm.get(k)]
    if out_m1 != out_m2:
        print("DISCORD twin is not deterministic:\n" + first_divergence(out_m1, out_m2))
        return 1
    if diffs:
        print(f"DISCORD fields {diffs}\n  strike: {out_a.strip()}\n  mirror: {out_m1.strip()}")
        return 1
    print(f"CONCORD strike and twin agree on {shared}; twin deterministic")
    print(f"  strike: {out_a.strip()}")
    print(f"  mirror: {out_m1.strip()}")
    return 0


def generic(path: Path, cmd_a, cmd_b) -> int:
    data = path.read_bytes()
    rc_a, out_a = run(cmd_a, data)
    rc_b, out_b = run(cmd_b, data)
    if out_a == out_b and rc_a == rc_b:
        print(f"CONCORD both weapons dance as one (rc={rc_a})")
        return 0
    print(f"DISCORD rc A={rc_a} B={rc_b}")
    div = first_divergence(out_a, out_b)
    if div:
        print(div)
    return 1


def main() -> int:
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "concord":
        return concord(Path(args[1]))
    if len(args) >= 5 and args[0] == "run":
        rest = args[2:]
        if rest and rest[0] == "--":
            rest = rest[1:]
        sep = rest.index("--")
        return generic(Path(args[1]), rest[:sep], rest[sep + 1:])
    print(__doc__)
    return 64


if __name__ == "__main__":
    sys.exit(main())
