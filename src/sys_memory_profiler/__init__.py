"""tracemalloc memory-delta profiler."""

from .core import format_report, profile_callable

__version__ = "0.1.0"
__all__ = ["format_report", "profile_callable"]
