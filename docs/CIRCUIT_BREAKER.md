# circuit_breaker (VoidFATHER)
- Check: POST /v1/circuit/check {key, policy?}
- Report: POST /v1/circuit/report {key, result: success|failure|reset}
- Policy: GET/POST /v1/circuit/policy
- State: GET /v1/circuit/state?key=.., POST /v1/circuit/state/reset
