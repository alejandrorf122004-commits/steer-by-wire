"""Optional timing records without extra motor or sensor transactions."""
import json
import time


class TimingLog:
    def __init__(self, enabled=False):
        self.enabled = enabled
        self.origin = time.monotonic()
        self.last_loop = None
        self.loop_gap_ms = 0.0
        self.calls = {}
        self.commands = []

    def loop(self):
        if not self.enabled:
            return
        now = time.monotonic()
        if self.last_loop is not None:
            self.loop_gap_ms = max(self.loop_gap_ms, 1000 * (now - self.last_loop))
        self.last_loop = now

    def record(self, name, started, target=None):
        if not self.enabled:
            return
        ended = time.monotonic()
        duration = 1000 * (ended - started)
        count, total, maximum = self.calls.get(name, (0, 0.0, 0.0))
        self.calls[name] = (count + 1, total + duration, max(maximum, duration))
        if target is not None:
            self.commands.append([round(started - self.origin, 6), round(duration, 3), target])

    def report(self):
        if not self.enabled:
            return ""
        result = {
            "t": round(time.monotonic() - self.origin, 6),
            "loop_gap_max_ms": round(self.loop_gap_ms, 3),
            "calls": {
                name: {"n": count, "mean_ms": round(total / count, 3), "max_ms": round(maximum, 3)}
                for name, (count, total, maximum) in self.calls.items()
            },
            "commands": self.commands,
        }
        encoded = json.dumps(result, separators=(",", ":"))
        self.calls = {}
        self.commands = []
        self.loop_gap_ms = 0.0
        return " timing=" + encoded
