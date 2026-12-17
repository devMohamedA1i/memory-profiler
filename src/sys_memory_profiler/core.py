"""tracemalloc-based function memory-delta profiler with top-allocator reports."""

from __future__ import annotations

import tracemalloc


def _parent_key(traceback):
    frame = traceback.tb_next
    name = frame.tb_frame.f_code.co_name if frame else "<root>"
    return name


def profile_callable(func, *args, runs=1, **kwargs):
    """Measure peak/alloc delta for func(*args, **kwargs) over `runs` calls."""
    tracemalloc.start()
    try:
        snapshots = []
        total_result = None
        for _ in range(int(runs)):
            start_current, _start_peak = tracemalloc.get_traced_memory()
            total_result = func(*args, **kwargs)
            current, peak = tracemalloc.get_traced_memory()
            snapshots.append(tracemalloc.take_snapshot())
            snapshots[-1]._peak = peak  # type: ignore[attr-defined]
            snapshots[-1]._delta = current - start_current  # type: ignore[attr-defined]
        first = snapshots[0]
        last = snapshots[-1]
        comparison = last.compare_to(first, "lineno")
        top = [
            {"size": stat.size, "count": stat.count, "traceback": str(stat.traceback)}
            for stat in sorted(comparison, key=lambda s: s.size_diff, reverse=True)[:10]
            if stat.size_diff > 0
        ]
        return {
            "result": total_result,
            "runs": int(runs),
            "last_delta_bytes": getattr(last, "_delta", 0),
            "peak_bytes": getattr(last, "_peak", 0),
            "top_allocations": top,
        }
    finally:
        tracemalloc.stop()


def format_report(report):
    lines = [
        f"runs={report['runs']} delta={report['last_delta_bytes']}B peak={report['peak_bytes']}B",
        "Top allocations (size_diff, count_diff):",
    ]
    for entry in report["top_allocations"][:5]:
        lines.append(f"  size={entry['size']} count={entry['count']}")
    return "\n".join(lines)
