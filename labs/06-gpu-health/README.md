# GPU health snapshot lab
Read-only NVIDIA GPU inventory and threshold checks, using Python 3.10+ standard library. No cloud or GPU needed for fixture mode.

```sh
python -m unittest discover -s tests -v
python gpu_health.py --file fixtures/incident.csv
# On a host with NVIDIA drivers:
python gpu_health.py
```
Exit 0 healthy, 1 threshold exceeded, 2 collection or parsing error. The synthetic fixture intentionally returns 1. Defaults: 85 C and 90% memory; these are educational thresholds, not vendor limits. Use `--temperature` and `--memory` to adjust. Memory occupancy alone does not indicate a fault. Unsupported telemetry (N/A) fails closed. No device changes, credentials or network calls. Live GPU execution is not validated; MIG, ECC, power and historical trends are outside scope.

## Incident exercise
Inspect the hot device and memory occupancy. On a real authorized host, compare with workload demand and vendor limits, inspect `nvidia-smi` and scheduler events, and escalate before changing workloads. Do not reset GPUs automatically. Change fixture temperature and memory to healthy values and verify exit 0. Compare utilization versus memory occupancy.

## Portfolio context and verification
This AI-assisted practice lab is a standalone, dependency-free CLI for one-off diagnostics and shell automation (exit codes 0/1/2). For continuous telemetry and dashboards, see [ai-infrastructure-monitoring](https://github.com/narender-akireddy/ai-infrastructure-monitoring). Both cover GPU CSV parsing; this lab adds UUID-based identity, an offline incident fixture and threshold-based exit codes.

On 2026-12-27, the recovered archive passed 10 unit tests, Python compilation, and the synthetic incident run (expected exit 1). Physical GPU execution and remote CI are not verified. The fixture is synthetic; do not use its results as a hardware benchmark.
