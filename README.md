# service-x (Zentinel test target)

A deliberately-buggy Python microservice used as the target repo for Zentinel local testing. Push this directory to a GitHub repo of your own and point Zentinel at it.

## What's in it

- `src/service_x/app.py` — FastAPI app: `/healthy`, `/buggy`
- `src/service_x/cart.py` — contains the intentional bug (`get_cart_item` does an unguarded dict lookup against an always-empty cart store)
- `src/service_x/logging_es.py` — ECS-shaped logger that ships errors to Elasticsearch
- `tests/` — sanity test only; Zentinel's patch agent should add the regression test for the bug

## Push to your GitHub

```bash
cd target_repo
git init -b main
git add -A
git commit -m "initial: service-x with intentional cart bug"
gh repo create <your-user>/service-x --public --source=. --push
```

Then in Zentinel's `.env`:

```env
GITHUB_REPO=<your-user>/service-x
PATCH_ALLOWED_GLOBS=src/**/*.py
```

## What Zentinel should do

1. Detect the `KeyError`/`cart lookup failed` cluster in Kibana.
2. Diagnose: root cause is the unguarded access in `src/service_x/cart.py:get_cart_item`.
3. Open a draft PR with:
   - A minimal fix (e.g. `return None` or raise `CartNotFoundError` when the user has no cart).
   - A regression test in `tests/` that fails on `main` and passes with the fix.
4. After human merge + redeploy, `zentinel run-verify` should auto-close the issue.

## Local run (without Docker)

```bash
pip install -r requirements.txt
ES_URL=http://localhost:9200 uvicorn service_x.app:app --reload --port 8080 --app-dir src
```
