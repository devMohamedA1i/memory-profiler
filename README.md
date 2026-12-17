# sys-memory-profiler

`tracemalloc`-based function memory-delta profiler emitting peak usage and top-allocator reports per call. Built with Python for systems utilities, schedulers, and process management, it is designed to run locally and be exercised entirely offline in tests.

## Problem

Memory regressions hide in allocations. This profiler wraps tracemalloc around a callable, snapshots before/after, and diffs by line to rank growth hotspots.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Profile the demo workload:

```bash
sys-memory-profiler --json
```

3. Python API:

```bash
python3 -c "from sys_memory_profiler import profile_callable; print(profile_callable(lambda: [str(i) for i in range(100)])['peak_bytes'])"
```

## Architecture

Each run records start-traced size, executes the callable, and snapshots; final-vs-first snapshot diffs (`compare_to`) rank lines by positive size growth. Peak bytes come from `get_traced_memory`.

## Usage

```python
from sys_memory_profiler import profile_callable, format_report

report = profile_callable(build_report, runs=3)
print(format_report(report))
```

CLI flags: `--size N` and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
