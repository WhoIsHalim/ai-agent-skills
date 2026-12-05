# Library catalog by job

One page per job, not per technology: pick the job you have, take the first option that fits, and read the "avoid" column before you commit. Version numbers are deliberately absent; check the current release before you pin anything.

## Backend: serving and data

| Job | Options | Choose when |
|---|---|---|
| HTTP framework | FastAPI, Django + DRF, Litestar, Flask, Starlette | FastAPI for async APIs with typed schemas; Django when you want ORM, admin and auth in one; Litestar for async with fewer moving parts |
| Validation and settings | Pydantic v2, msgspec, pydantic-settings | Typed boundaries; msgspec when serialization speed matters |
| ORM / query layer | SQLAlchemy 2.0, Django ORM, Piccolo, raw SQL with asyncpg | SQLAlchemy for control; asyncpg + raw SQL for the hottest paths |
| Migrations | Alembic, Django migrations, Atlas, sqitch | Alembic with SQLAlchemy; Atlas when you want declarative schema diffing |
| Postgres driver | asyncpg, psycopg 3 | asyncpg for throughput, psycopg 3 for sync code and COPY |
| Connection pooling | PgBouncer, PgCat, PgDog | Any pooler beats per-process pools; PgCat and PgDog add sharding and balancing |
| Cache | Redis (Valkey as the open fork), Memcached, in-process LRU | Redis for structures and locks; Memcached for plain objects |
| Search | Postgres full-text + pgvector, OpenSearch, Meilisearch, Typesense | Start in Postgres; move when relevance or scale demands it |
| Background jobs | RQ, arq, Huey, Celery, Dramatiq, Taskiq | Small apps: RQ/arq. Large, varied workloads: Celery or Dramatiq |
| Durable workflows | Temporal, Restate, custom state machine | Multi-step processes that must resume after a crash |
| API docs | OpenAPI generated from code, Redoc, Scalar | Contract-first teams generate from the spec instead |
| Rate limiting | Gateway or reverse proxy, Redis token bucket, slowapi | At the edge for coarse limits, in-app for per-tenant fairness |

## Backend: observability, testing, delivery

| Job | Options | Choose when |
|---|---|---|
| Tracing and metrics | OpenTelemetry SDK plus a collector | Always; it is the vendor-neutral path |
| Metrics store | Prometheus, Mimir, VictoriaMetrics | Prometheus to start; the others when retention or cardinality grows |
| Logs | Loki, OpenSearch, ClickHouse | Loki if you already run Grafana |
| Dashboards and alerts | Grafana, plus Alertmanager or Grafana Alerting | One place for dashboards and paging |
| Local all-in-one | grafana/otel-lgtm container | One container with OTel, Loki, Tempo, Mimir, Grafana for dev and demos |
| Load testing | k6, Vegeta, Locust, Gatling | k6 for scripted scenarios, Vegeta for simple constant-rate, Locust when the team writes Python |
| API contract testing | Schemathesis, Dredd, Pact | Schemathesis for property-based fuzzing against OpenAPI |
| Property-based testing | Hypothesis | Any parser, serializer or money calculation |
| Mutation testing | mutmut, cosmic-ray | When coverage is high but tests feel weak |
| Security scanning | Semgrep, CodeQL, Bandit, pip-audit, Trivy, Grype, Gitleaks | Semgrep for custom rules, Bandit for Python, Trivy/Grype for images, Gitleaks for secrets |
| Dependency updates | Dependabot, Renovate | Renovate for grouping and scheduling control |

## Web design and front end

| Job | Options | Choose when |
|---|---|---|
| Styling | Plain CSS with custom properties, Tailwind CSS, CSS Modules, vanilla-extract | Tailwind for speed at scale, plain CSS when the design is bespoke |
| Headless primitives | Base UI, Radix UI, React Aria | Never hand-build a combobox, menu, dialog or date picker |
| Styled components | shadcn/ui (over Base UI, Radix or React Aria), Park UI, Mantine, Chakra | shadcn when you want the code in your repo |
| Data tables | TanStack Table, AG Grid, MUI X Data Grid | TanStack for control, AG Grid for heavy enterprise grids |
| Charts | Recharts, visx, ECharts, Chart.js, D3 | Recharts for dashboards, ECharts for large datasets, D3 for custom |
| Forms | React Hook Form + Zod, TanStack Form, Conform | Schema validation shared with the server |
| Animation | CSS transitions and keyframes, Web Animations API, Motion (formerly Framer Motion), GSAP, Anime.js, Lenis for smooth scroll | CSS first; Motion for React layout and exit; GSAP for timeline-heavy marketing work |
| Icons | Lucide, Phosphor, Heroicons | One set, sized by the type scale |
| Fonts | Variable fonts, fontsource, next/font | Self-host, subset, preload one weight |
| Accessibility testing | axe-core, Playwright axe, Pa11y, Lighthouse | axe in CI, manual keyboard and screen-reader passes always |

## Mobile

| Job | Options | Choose when |
|---|---|---|
| Cross-platform | React Native + Expo, Flutter, Kotlin Multiplatform | Expo unless a native module forces bare workflow |
| Navigation | Expo Router, React Navigation | File-based routing for new apps |
| Lists | FlashList, FlatList | FlashList past a few hundred rows |
| Images | expo-image, FastImage | Disk cache and off-thread decode |
| Local data | expo-sqlite, WatermelonDB, MMKV, AsyncStorage | SQLite for queryable data, MMKV for flags and small state |
| Server state | TanStack Query | Retries, caching and background refresh you would otherwise hand-roll |
| Animation | Reanimated, Gesture Handler, Skia | UI-thread animation and gestures |
| Crash and perf | Sentry, Firebase Crashlytics, Emerge Tools | One crash reporter, one size and startup tracker |
| Release | EAS Build and Update, Fastlane | OTA needs a runtime-version pin and a fallback bundle |

## Devops

| Job | Options | Choose when |
|---|---|---|
| CI | GitHub Actions, GitLab CI, Buildkite, CircleCI | Actions for repos already on GitHub; Buildkite for large self-hosted fleets |
| Container build | Docker BuildKit, Buildah, Kaniko, Depot | BuildKit with cache mounts; Depot or Kaniko for remote or rootless builds |
| Orchestration | Kubernetes, Nomad, ECS, Fly.io, Railway | Kubernetes when you need the ecosystem; managed platforms until then |
| IaC | Terraform or OpenTofu, Pulumi, AWS CDK, Crossplane | Terraform/OpenTofu as the default; Pulumi if the team prefers real languages |
| Config and secrets | Vault, SOPS + age, cloud secret managers, External Secrets Operator | Cloud manager if you are already there; Vault for multi-cloud |
| Progressive delivery | Argo Rollouts, Flagger, feature flags (Unleash, GrowthBook) | Canary when you can measure per cohort |
| Policy | OPA/Gatekeeper, Kyverno, Conftest | Admission control for clusters, Conftest for pipeline checks |
| Cost | Kubecost, OpenCost, cloud cost exports | Label everything, or nobody can attribute spend |

## Data and AI

| Job | Options | Choose when |
|---|---|---|
| LLM access | Provider SDKs, LiteLLM, OpenRouter | LiteLLM when you need one interface across providers and fallbacks |
| Orchestration | Plain code, LangGraph, LlamaIndex, DSPy, Pydantic AI | Plain code first; frameworks when you need graphs, tracing or prompt optimization |
| Retrieval | pgvector, Qdrant, Weaviate, Milvus, LanceDB | pgvector if you already run Postgres; dedicated stores past tens of millions of vectors |
| Hybrid search | Postgres full-text + pgvector with reciprocal rank fusion, OpenSearch hybrid, Vespa | Hybrid almost always beats vectors alone |
| Reranking | Cohere Rerank, cross-encoder models, ColBERT | Rerank 20-50 candidates down to 3-8 |
| Evaluation | Promptfoo, DeepEval, Ragas, LangSmith, custom harness | Custom harness when the metric is your own; Promptfoo for fast prompt diffs |
| Guardrails | JSON schema validation, Pydantic, guardrail models | Schema validation always; guard models for user-facing free text |
| Data pipelines | dbt, Airflow, Dagster, Prefect, DuckDB | dbt for SQL transforms, Dagster for asset-based orchestration |
| Experiment tracking | MLflow, Weights & Biases | Anything with a model to tune |

## Content, video and social

| Job | Options | Choose when |
|---|---|---|
| Script and caption timing | A small script (see `examples/content-creation`), Descript, CapCut | Automate the arithmetic, keep the judgement human |
| Editing | DaVinci Resolve, Premiere Pro, Final Cut, CapCut | Resolve for colour and cost, CapCut for speed |
| Captions | Whisper-based tools, platform auto-captions, manual pass | Always a manual pass for names and dialect |
| Audio repair | Resolve Fairlight, Audition, iZotope RX | RX for restoration, anything for level and noise |
| Scheduling | Buffer, Later, Metricool, native schedulers | Native schedulers keep features that third parties lose |
| Measurement | Platform analytics, a UTM convention, a simple sheet | One convention beats five dashboards |

## How to keep this list honest

Every entry here is a starting point, not a verdict. Before adopting: check the licence, the last release date, the open issue count, whether the project takes security reports, and whether you could replace it in a week. A library you cannot remove is a dependency you do not control.

Sources behind the newer entries (checked 5 December 2026): pganalyze's PgCat vs pgbouncer comparison, Instacart's PgCat adoption write-up, the PgDog pooler comparison, a 2026 Python task-queue comparison (Celery, Dramatiq, RQ, arq, Taskiq, Streaq), Grafana's `otel-lgtm` all-in-one observability image, 2026 load-testing comparisons (k6, Vegeta, Locust, Gatling, Artillery), and 2026 write-ups on DevSecOps scanning with Semgrep, Bandit and Trivy.
