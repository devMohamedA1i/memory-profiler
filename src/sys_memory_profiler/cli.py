"""CLI for sys-memory-profiler."""

from __future__ import annotations

import argparse
import json

from . import __version__
from .core import format_report, profile_callable


def _demo_workload(n=5000):
    data = [x * x for x in range(n)]
    texts = [str(x) for x in data]
    return len(texts)


def build_parser():
    p = argparse.ArgumentParser(
        prog="sys-memory-profiler", description="Memory delta profiler demo."
    )
    p.add_argument("--size", type=int, default=2000)
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    report = profile_callable(lambda: _demo_workload(args.size), runs=1)
    report["top_allocations"] = [
        {k: v for k, v in entry.items() if k != "traceback"} for entry in report["top_allocations"]
    ]
    print(json.dumps(report, indent=2) if args.json else format_report(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
