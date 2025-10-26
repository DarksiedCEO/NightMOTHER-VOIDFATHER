# circuit_breaker: Half-Open Parallel Probes
- `half_open_parallel`: maximum concurrent probe checks while HALF-OPEN.
- `half_open_allowed`: probes that must succeed to transition back to CLOSED.
- On success/failure report, inflight counter is decremented.
