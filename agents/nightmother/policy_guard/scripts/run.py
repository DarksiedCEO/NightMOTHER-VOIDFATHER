from pathlib import Path
import json, uuid

def _load_rules(path: str = 'docs/policy_guard.rules.json'):
    p = Path(path)
    if not p.exists():
        return {'mode':'enforce','logic':'all','deny_override': True,'rules':[]}
    return json.loads(p.read_text(encoding='utf-8'))

def _match_if(cond: dict, ctx: dict) -> bool:
    if not cond:
        return True
    for k,v in cond.items():
        if k == 'any' and isinstance(v, list):
            return any(_match_if(c, ctx) for c in v)
        if k == 'not' and isinstance(v, dict):
            return not _match_if(v, ctx)
        if k in ('any','not'):
            continue
        if ctx.get(k) != v:
            return False
    return True

def run(payload: dict):
    ctx = payload.get('context') or {}
    rules = payload.get('rules') or _load_rules()
    logic = (rules.get('logic') or 'all').lower()
    deny_override = bool(rules.get('deny_override', True))
    mode = (rules.get('mode') or 'enforce').lower()  # 'enforce'|'monitor'
    # priority: lower number means higher priority; severity: 'low'|'med'|'high'
    annotated = []
    for idx, r in enumerate(rules.get('rules', [])):
        if _match_if(r.get('if', {}), ctx):
            annotated.append({
                'i': idx,
                'priority': int(r.get('priority', 100)),
                'then': r.get('then','deny'),
                'severity': (r.get('severity') or 'low').lower(),
                'reason': r.get('reason','')
            })
    # Sort hits by priority then original index (stable deterministic order)
    hits = sorted(annotated, key=lambda h: (h['priority'], h['i']))

    matched_deny = any(h['then']=='deny' for h in hits)
    matched_allow = any(h['then']=='allow' for h in hits)

    if deny_override and matched_deny:
        decision = 'deny'
    else:
        if logic == 'any':
            decision = 'allow' if matched_allow and not matched_deny else ('deny' if matched_deny else 'allow')
        else:
            if hits:
                decision = 'allow' if all(h['then']=='allow' for h in hits) else 'deny'
            else:
                decision = 'allow'
    # monitor mode reports decision but caller can treat as advisory
    trace_id = str(uuid.uuid4())
    out = {
        'ok': True,
        'decision': decision,
        'monitor': (mode == 'monitor'),
        'hits': hits,
        'context': ctx,
        'deny_override': deny_override,
        'trace_id': trace_id
    }
    try:
        # append trace to docs
        from pathlib import Path as _P, json as _json
        tp = _P('docs')/'policy_guard.traces.jsonl'
        tp.parent.mkdir(parents=True, exist_ok=True)
        with tp.open('a', encoding='utf-8') as f:
            f.write(_json.dumps(out)+'\n')
    except Exception:
        pass
    return out
