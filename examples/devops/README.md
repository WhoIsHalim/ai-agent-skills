# DevOps example

Three files to compare your own setup against: a container that cannot be turned into a shell, a deployment that survives losing a node, and a pipeline that promotes the artifact it tested.

| File | The failure it prevents |
|---|---|
| `Dockerfile` | Build tools and root in production; a healthcheck that restarts every pod on a database blip |
| `deployment.yaml` | Readiness and liveness conflated; a rollout dropping the service below capacity; a container that can write to its own filesystem |
| `ci.yml` | Testing a different artifact than the one deployed; a migration that locks a table reaching production |

## Check the claims

```bash
python3 -c "import yaml; list(yaml.safe_load_all(open('deployment.yaml'))); yaml.safe_load(open('ci.yml')); print('yaml ok')"
docker build -t api:test . && docker run --rm api:test id -u      # expect 10001, not 0
kubectl apply --dry-run=server -f deployment.yaml
```

## What is deliberately missing

No ingress, no autoscaler, no service mesh, no secrets manager. Those are environment decisions, and a copied manifest carrying someone else's autoscaling numbers is worse than no manifest.
