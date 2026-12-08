"""Append and verify a local hash-linked supply-chain event trail."""

import json
from dataclasses import dataclass
from hashlib import sha256

GENESIS = "0" * 64


@dataclass(frozen=True)
class Event:
    sequence: int
    timestamp: str
    actor: str
    action: str
    previous_hash: str
    digest: str


def _digest(sequence: int, timestamp: str, actor: str, action: str, previous_hash: str) -> str:
    payload = json.dumps(
        [sequence, timestamp, actor, action, previous_hash],
        separators=(",", ":"),
        ensure_ascii=False,
    )
    return sha256(payload.encode("utf-8")).hexdigest()


def append_event(
    events: list[Event],
    *,
    timestamp: str,
    actor: str,
    action: str,
) -> list[Event]:
    """Return a new trail with one event; inputs must be explicit and non-empty."""
    if not timestamp.strip() or not actor.strip() or not action.strip():
        raise ValueError("timestamp, actor, and action are required")
    if not verify_trail(events):
        raise ValueError("cannot append to an invalid trail")
    previous_hash = events[-1].digest if events else GENESIS
    event = Event(
        sequence=len(events) + 1,
        timestamp=timestamp,
        actor=actor,
        action=action,
        previous_hash=previous_hash,
        digest=_digest(len(events) + 1, timestamp, actor, action, previous_hash),
    )
    return [*events, event]


def verify_trail(events: list[Event]) -> bool:
    """Check sequence continuity, links, and event digests."""
    previous_hash = GENESIS
    for index, event in enumerate(events, start=1):
        if event.sequence != index or event.previous_hash != previous_hash:
            return False
        if event.digest != _digest(
            event.sequence, event.timestamp, event.actor, event.action, event.previous_hash
        ):
            return False
        previous_hash = event.digest
    return True
