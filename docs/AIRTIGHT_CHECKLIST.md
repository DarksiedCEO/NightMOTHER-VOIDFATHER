# Airtight / Wartime Final Checklist
- [x] Chaos/flap tests for breaker (half-open slots, cooldown=0)
- [x] Policy fuzz contexts; deny_override stability
- [x] Invariants: consistent JSON shape for write endpoints
- [x] Metrics survives chaos
- [ ] Add pre-commit + type checks (pyright/mypy) in CI
- [ ] SBOM + provenance stubs (SLSA) gated in CI
- [ ] Dependency pinning + vulnerability scan
- [ ] Load profile (p99 latency) for key routes
- [ ] Periodic chaos run in CI nightly
