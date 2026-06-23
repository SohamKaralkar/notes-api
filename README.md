# notes-api

> **Your Kubernetes course portfolio repo.** Every lecture from L07 onward ships exactly one Pull Request to this repository. By L30 it has ~24 commits, a green CI badge, signed container images, GitOps-managed deploys, observability, security policies, and a RAG capstone. That repo is what you show a hiring manager.

---

## What is this?

This is the seed of your `notes-api` project. It's a tiny Python (Flask) service that lets you save and retrieve notes. The app is deliberately small — its job is to give you a real thing to put on Kubernetes, not to be impressive code.

By the end of the course this same repo will host:

- A multi-environment Helm chart
- A signed-image CI pipeline (GitHub Actions + Cosign)
- An HPA + load test harness
- Prometheus metrics, Grafana dashboards, Loki log queries
- NetworkPolicy + PSA + Trivy scanning
- A capstone `/ask` endpoint backed by Qdrant + a tiny LLM (RAG)

---

## How to start (do this at the beginning of L07)

1. Click **"Use this template"** on the template repo on GitHub.
2. Name your copy `notes-api`. **Make it public** — recruiters will read it.
3. Clone your copy locally:
   ```bash
   git clone git@github.com:<you>/notes-api.git
   cd notes-api
   ```
4. Verify it runs locally:
   ```bash
   pip install -r requirements.txt
   python app/app.py
   # in another terminal:
   curl http://localhost:8080/notes
   ```

You should see `[]` — an empty list of notes.

---

## How the course uses this repo

| Lecture | Branch name | What this lecture adds |
| ------- | ----------- | ---------------------- |
| L07 | `feature/l07-deployment-service` | `Dockerfile`, `k8s/deployment.yaml`, `k8s/service.yaml` |
| L08 | `feature/l08-ingress` | `k8s/ingress.yaml`, README update |
| L09 | `feature/l09-configmap-secret` | `k8s/configmap.yaml`, `k8s/secret.yaml`, env wiring in app |
| L10 | `feature/l10-pvc` | `k8s/pvc.yaml`, app writes to mounted path |
| L11 | `feature/l11-probes` | `/healthz` + `/ready` endpoints, probes in deployment |
| 🏁 M1 | `git tag v0.1.0` | "It runs." |
| L12 | `feature/l12-rollout` | `Makefile` with `rollback` target |
| L13 | `feature/l13-limits` | `resources:` block |
| L14 | `feature/l14-hpa` | `k8s/hpa.yaml`, `bench/load.sh` |
| L15 | `feature/l15-ci` | `.github/workflows/build.yml` |
| L16 | `feature/l16-cosign` | Sign + verify in CI |
| 🏁 M2 | `git tag v0.2.0` | "It ships itself." |
| L17 | `feature/l17-helm-chart` | `charts/notes-api/` replaces raw YAMLs |
| L18 | `feature/l18-helm-environments` | `values-dev.yaml`, `values-prod.yaml` |
| L19 | (new repo) | Create `notes-api-gitops` |
| L20 | `feature/l20-argocd-multi-env` | ApplicationSet in GitOps repo |
| L21 | `feature/l21-kustomize` | One overlay using kustomize |
| 🏁 M3 | `git tag v0.3.0` | "It deploys itself." |
| L22 | `feature/l22-prometheus` | `/metrics` endpoint, ServiceMonitor |
| L23 | `feature/l23-grafana` | dashboard JSON, PrometheusRule |
| L24 | `feature/l24-logs` | structured JSON logs |
| L25 | `feature/l25-networkpolicy` | default-deny + allow rules |
| L26 | `feature/l26-security` | non-root, read-only-rootfs, Trivy in CI |
| 🏁 M4 | `git tag v1.0.0` | "It's production-grade." |
| L27 | `feature/l27-rag-architecture` | `notes-rag/` directory + diagram |
| L28 | `feature/l28-ollama` | Ollama Deployment, `/embed` endpoint |
| L29 | `feature/l29-rag-wire` | Qdrant + `/ask` endpoint |
| L30 | `feature/l30-capstone` | demo recording link, interview-prep filled in |

---

## How to ship a PR for a lecture (every lecture, same shape)

```bash
git checkout main
git pull
git checkout -b feature/lXX-<slug>

# do the lab — add files, edit YAMLs

git add .
git commit -m "LXX: <what shipped, in one line>"
git push -u origin feature/lXX-<slug>
gh pr create --title "LXX — <slug>" --body "Lab for lecture LXX."
```

After the PR is merged:

```bash
git checkout main
git pull
# verify on cluster:
kubectl apply -f k8s/
```

When you hit a milestone:

```bash
git tag -a v0.X.0 -m "Milestone X: <name>"
git push origin v0.X.0
```

Then record a 90-sec demo and add a link to the README under the milestone heading.

---

## How to do homework

Every lecture has a `🏋️ HOMEWORK` section. The pattern is:

1. Open a new branch from `main`: `git checkout -b homework/lXX-<your-name>`.
2. Make the changes the homework asks for.
3. Run the **acceptance check** command from the lecture.
4. Open a PR titled `homework/lXX-<your-name>`. **Paste the acceptance-check output in the PR description.**

You can self-merge homework PRs — they're for your own record. The acceptance-check output in the PR description is what you'd show in an interview when someone asks *"how did you learn Kubernetes?"*

---

## Milestones

This README will get four new sections as you progress:

- [ ] 🏁 **M1 — "It runs."** (after L11) — demo link
- [ ] 🏁 **M2 — "It ships itself."** (after L16) — demo link
- [ ] 🏁 **M3 — "It deploys itself."** (after L21) — demo link
- [ ] 🏁 **M4 — "It's production-grade."** (after L26) — demo link
- [ ] 🎓 **Capstone — "It's smart."** (after L30) — demo link

Tick each one when you record its demo and link the recording.

---

## Folder layout (at the start — L07)

```
notes-api/
├── README.md              ← this file
├── app/
│   └── app.py             ← the Flask service
├── requirements.txt       ← Python deps
├── Dockerfile             ← added in L07
├── k8s/                   ← raw manifests, used L07–L16
├── charts/                ← Helm chart, added L17, replaces k8s/
├── bench/                 ← load tests, added L14
├── notes-rag/             ← capstone, added L27
├── interview-prep/        ← your own answers
│   ├── lXX-questions.md   ← one file per lecture you completed
│   └── README.md
├── .gitignore
└── .editorconfig
```

---

## Why this matters in interviews

Most candidates show up with one of two things:
- A pile of Udemy completion certificates.
- A tutorial app deployed once and never touched again.

You will show up with:
- One public GitHub repo with 24 commits, real PRs, four signed-off milestones, and a green CI badge.
- A second GitOps repo whose history shows you understand pull-based deploys.
- A folder of interview answers you wrote yourself, tied to concrete files in the repo.

When an interviewer asks *"have you used Helm in production?"* — the answer isn't *"I watched a video about it."* The answer is *"yes, see [commit hash] where I split the chart into dev/prod overlays."*

That's the difference this repo is for.
