test:
	PYTHONPATH=$$(pwd)/src API_TOKEN=dev-token pytest -q
run:
	python apps/api/src/run.py

lint:
	@echo 'lint placeholder'

smoke:
	bash tools/smoke.sh

routes:
	PYTHONPATH=$$(pwd)/src python tools/list_routes.py


test-unit:
	PYTHONPATH=$$(pwd)/src API_TOKEN=dev-token pytest -q tests/unit


t:
	PYTHONPATH=$$(pwd)/src API_TOKEN=dev-token pytest -q


dev:
	API_TOKEN=dev-token python apps/api/src/run.py

diag:
	PYTHONPATH=$$(pwd)/src API_TOKEN=dev-token python - <<'PY2'
	from fastapi.routing import APIRoute
	from api import app
	for r in sorted([r for r in app.routes if isinstance(r, APIRoute)], key=lambda x: x.path):
		print(r.path, ','.join(sorted(list(r.methods))))
PY2

docs:
	@ls -1 docs | sed 's/^/- /'

cb-check:
	PYTHONPATH=$$(pwd)/src python tools/cb_check.py default
cb-fail:
	PYTHONPATH=$$(pwd)/src python tools/cb_fail.py default
cb-ok:
	PYTHONPATH=$$(pwd)/src python tools/cb_ok.py default


hardening:
	PYTHONPATH=$$(pwd)/src API_TOKEN=dev-token pytest -q tests/unit/test_cb_chaos_flap.py tests/unit/test_pg_fuzz.py tests/unit/test_write_invariants.py tests/unit/test_metrics_chaos_snapshot.py
