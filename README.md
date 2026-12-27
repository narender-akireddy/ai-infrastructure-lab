# AI Infrastructure Engineering & Operations Lab

An AI-assisted, hands-on learning portfolio focused on operating and engineering reliable AI infrastructure. This repository is the index and home for small, standalone operational exercises. The specialized repositories below contain larger projects.

## Portfolio map

| Project | Focus |
| --- | --- |
| [Containerized AI service](https://github.com/narender-akireddy/ai-fastapi-docker-k8s) | FastAPI, Docker, Kubernetes, probes and metrics |
| [AWS infrastructure](https://github.com/narender-akireddy/aws-ai-infrastructure-terraform) | Terraform, VPC, EKS, IAM and GPU node groups |
| [LLM inference gateway](https://github.com/narender-akireddy/gpu-llm-inference-vllm) | vLLM, streaming, model serving, GPU scheduling |
| [Observability platform](https://github.com/narender-akireddy/ai-infrastructure-monitoring) | Prometheus, Grafana, GPU telemetry and alerts |
| [Integrated AI platform](https://github.com/narender-akireddy/production-ai-platform) | API gateway, rate limiting, circuit breakers and rollout patterns |

## Standalone labs

| Lab | Verification |
| --- | --- |
| [06 — GPU health snapshot](labs/06-gpu-health/) | 10 local unit tests passed; synthetic incident smoke test passed; hardware validation pending |

Run the GPU lab from the repository root:

```sh
cd labs/06-gpu-health
python -m unittest discover -s tests -v
python gpu_health.py --file fixtures/incident.csv
```

The fixture intentionally returns exit code 1 for a simulated incident. No GPU or cloud account is needed.

## Engineering approach

- Prefer reproducible local exercises, automated tests, reviewable pull requests and documented limitations.
- Keep secrets, employer code and proprietary data out of public repositories.
- Never deploy paid cloud infrastructure as part of automated portfolio updates.
- Clearly distinguish synthetic data, mocked tests, and real infrastructure validation. The projects are AI-assisted educational work, not claims of personal production experience.
- The five linked repositories were inspected for scope and duplication; their tests were not rerun during this import.

## Next milestones

Recover missing original archives before importing; avoid copying existing implementations. Prioritize incident triage, real local Kubernetes verification, GPU scheduling and measured inference performance when suitable free test environments are available.
