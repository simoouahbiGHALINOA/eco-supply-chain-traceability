# eco-supply-chain-traceability

An in-memory, hash-linked event trail for supply-chain handoffs.

## What this project does

A Python starter that appends timestamped handoff events to a verifiable hash-linked sequence. It is an integrity demonstration, not immutable storage or proof of a real-world shipment.

## What you will find

- A small, typed domain library implementing the core behavior.
- A runnable command-line example with no external service dependency.
- Focused tests for supported behavior and invalid inputs.
- CI checks and short design/development notes.

## Requirements

- Python 3.11 or newer; development checks use Ruff.

## Run the example

```powershell
python -m pip install -e '.[dev]'
python -m eco_supply_chain_traceability
```

## Validate changes

```powershell
ruff check .
python -m unittest discover -s tests -v
python -m pip wheel --no-deps --no-build-isolation . -w dist
```

## Boundaries

This repository is a working starter, not a production-ready platform. The README and [architecture notes](docs/architecture.md) describe what is intentionally out of scope. No license is granted by this repository unless one is added separately.

## Documentation

- [Architecture](docs/architecture.md)
- [Development](docs/development.md)
