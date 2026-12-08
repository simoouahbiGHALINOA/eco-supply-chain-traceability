"""Print a two-step synthetic handoff trail."""

from . import append_event


def main() -> None:
    trail = append_event([], timestamp="2026-01-01T10:00:00Z", actor="warehouse", action="packed")
    trail = append_event(
        trail, timestamp="2026-01-01T12:00:00Z", actor="carrier", action="collected"
    )
    for event in trail:
        print(f"{event.sequence} {event.actor}: {event.action} [{event.digest[:12]}]")


if __name__ == "__main__":
    main()
