# Containers and Kubernetes

## Dockerfile that stays small and safe

```dockerfile
# build stage
FROM node:22-alpine AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build && npm prune --omit=dev

# runtime stage
FROM node:22-alpine
ENV NODE_ENV=production
WORKDIR /app
RUN addgroup -S app && adduser -S app -G app
COPY --from=build --chown=app:app /app/node_modules ./node_modules
COPY --from=build --chown=app:app /app/dist ./dist
USER app
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=3s CMD wget -qO- http://127.0.0.1:3000/healthz || exit 1
CMD ["node", "dist/server.js"]
```

- Multi-stage build; runtime image carries no compilers or source.
- Non-root user, read-only filesystem where possible.
- `.dockerignore` for `.git`, `node_modules`, tests, secrets.
- One process per container. Log to stdout.
- Pin base image digests for reproducibility in production.

## Kubernetes: the settings that actually matter

| Setting | Wrong | Right |
|---|---|---|
| Resource requests | Missing (scheduler guesses) | Set from measured p95 usage |
| Resource limits | Memory limit far above request | Memory limit close to request; CPU limit often omitted to avoid throttling |
| Readiness probe | Same as liveness | Readiness fails when dependencies are down; liveness only restarts a hung process |
| Liveness probe | Aggressive interval | Slow: `initialDelaySeconds` above your p99 start time, few failures |
| Shutdown | Killed mid-request | `preStop` sleep + `terminationGracePeriodSeconds` above the longest request |
| Replicas | One | At least two, with a PodDisruptionBudget |
| Autoscaling | On CPU only | On CPU plus a request-rate or queue-depth metric |

## Deploy mechanics

- `maxSurge: 1`, `maxUnavailable: 0` for zero-downtime rolling updates.
- `Rollback`: `kubectl rollout undo` works only if the previous ReplicaSet is still there; keep revision history.
- Jobs and CronJobs for migrations and batch work; never in the app's entrypoint.
- HorizontalPodAutoscaler needs metrics-server and realistic targets; test that scaling actually happens under load.

## Config, secrets, state

- ConfigMaps for non-secret config; Secrets are base64, not encryption. Use an external secret manager or sealed secrets plus encryption at rest.
- Mount secrets as files rather than env vars where the app can read them, so they do not leak into crash dumps or child processes.
- Persistent volumes: know the reclaim policy and the backup path. StatefulSets need a tested restore.

## Cost and hygiene

- Namespace per environment with resource quotas, so a runaway job cannot starve production.
- Right-size requests from real usage; over-requesting is the most common waste.
- Delete idle preview environments automatically.
- Track cost per namespace or label; if nobody owns it, nobody reduces it.
