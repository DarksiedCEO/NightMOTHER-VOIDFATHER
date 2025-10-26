# policy_guard Precedence
- `deny_override` (default: true): any matching deny wins overall.
- Rule conditions support:
  - direct equality: {"env":"prod"}
  - OR: {"any":[{"region":"eu"},{"region":"us"}]}
  - NOT: {"not":{"tenant":"banned"}}
- Global `logic` ('all'/'any') applies when deny_override is false or no denies matched.
