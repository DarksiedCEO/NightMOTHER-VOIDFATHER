import time, json
from pathlib import Path

def _load_json(path, default):
    p = Path(path)
    if not p.exists():
        return default
    try:
        return json.loads(p.read_text(encoding='utf-8'))
    except Exception:
        return default

def _save_json(path, obj):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=2), encoding='utf-8')

_REG = {"keys":{}}
def _now(): return int(time.time())

def _get_policy(payload):
    base = {"failure_threshold":3,"window_seconds":30,"cooldown_seconds":15,"half_open_allowed":1,"half_open_parallel":1,"disable": False}
    pol = payload.get("policy") or _load_json("docs/circuit_breaker.policy.json", base)
    for k,v in base.items():
        pol.setdefault(k,v)
    return pol

    base = {"failure_threshold":3,"window_seconds":30,"cooldown_seconds":15,"half_open_allowed":1,"half_open_parallel":1}
    pol = payload.get("policy") or _load_json("docs/circuit_breaker.policy.json", base)
    for k,v in base.items():
        pol.setdefault(k,v)
    return pol

def _gc(events, window):
    cutoff = _now() - window
    return [e for e in events if e >= cutoff]

def _state_for(key):
    if not _REG["keys"]:
        disk = _load_json("docs/circuit_breaker.state.json", {"keys":{}})
        _REG["keys"].update(disk.get("keys",{}))
    return _REG["keys"].setdefault(key, {"state":"closed","failures":[],"open_since":0,"half_open_trials":0,"half_open_inflight":0})

def _persist():
    try: _save_json("docs/circuit_breaker.state.json", _REG)
    except Exception: pass


def _derive_key(payload, base):
    route = (payload.get('route') or '').strip()
    return f"{base}:{route}" if route else base

def run(payload: dict):

    key = (payload.get("key") or "default").strip()
    action = (payload.get("action") or "check").lower()
    pol = _get_policy(payload)
    st = _state_for(key)

    if pol.get('disable'):
        return {'ok': True, 'key': key, 'state': 'closed', 'decision': 'allow', 'policy': pol}
    now = _now()

    st["failures"] = _gc(st.get("failures",[]), pol["window_seconds"])

    # Cooldown gate
    if st["state"] == "open" and now - st.get("open_since",0) >= pol["cooldown_seconds"]:
        st["state"] = "half-open"
        st["half_open_trials"] = 0
        st["half_open_inflight"] = 0

    decision = "allow"

    if action == "reset":
        st.update({"state":"closed","failures":[],"open_since":0,"half_open_trials":0,"half_open_inflight":0})
    elif action == "failure":
        st["failures"].append(now)
        if st["state"] == "closed":
            if len(st["failures"]) >= pol["failure_threshold"]:
                st["state"] = "open"; st["open_since"] = now
        elif st["state"] == "half-open":
            st["state"] = "open"; st["open_since"] = now
        # reduce inflight on completion
        if st["half_open_inflight"] > 0:
            st["half_open_inflight"] -= 1
    elif action == "success":
        if st["state"] == "half-open":
            st["half_open_trials"] = st.get("half_open_trials",0) + 1
            if st["half_open_trials"] >= pol["half_open_allowed"]:
                st.update({"state":"closed","failures":[],"open_since":0,"half_open_trials":0,"half_open_inflight":0})
        if st["half_open_inflight"] > 0:
            st["half_open_inflight"] -= 1
    elif action == "check":
        pass

    # Decision gate
    if st["state"] == "open":
        decision = "deny"
    elif st["state"] == "half-open":
        # allow only if we have slots for probes
        slots = pol.get("half_open_parallel",1)
        if st.get("half_open_inflight",0) < int(slots):
            decision = "allow"
            # reserve slot only on checks (probe start)
            if action == "check":
                st["half_open_inflight"] = st.get("half_open_inflight",0) + 1
        else:
            decision = "deny"

    # try metrics
    try:
        from core.telemetry.metrics import inc
        inc(f"circuit_state:{st['state']}")
    except Exception:
        pass

    _persist()
    return {"ok": True, "key": key, "state": st["state"], "failures": len(st["failures"]),
            "open_since": st.get("open_since",0), "half_open_trials": st.get("half_open_trials",0),
            "half_open_inflight": st.get("half_open_inflight",0),
            "decision": decision, "policy": pol}
