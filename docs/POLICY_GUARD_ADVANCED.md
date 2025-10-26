# policy_guard Advanced
- severity: 'low'|'med'|'high' (metadata)
- priority: lower runs first; hits sorted by (priority, index)
- deny_override: if true, any deny hit wins
- trace_id: each evaluation emits a JSONL line to docs/policy_guard.traces.jsonl
