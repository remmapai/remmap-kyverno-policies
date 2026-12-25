# Disallow Host Namespaces

Sharing the host process, IPC, or network namespace lets a Pod observe or interact with processes outside its sandbox. This policy rejects Pods that set hostPID, hostIPC, or hostNetwork to true.

| Field | Value |
|---|---|
| Policy | `disallow-host-namespaces` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Pod Security Standards (Baseline) |
| Severity | medium |
| Subject | Pod |
| Default action | Audit |
| Rules | `host-namespaces` |

## Standards mapping

- Pod Security Standards: Baseline
- CIS Kubernetes Benchmark: minimize admission of containers sharing host PID, IPC, or network namespaces

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.1.0/disallow-host-namespaces/disallow-host-namespaces.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy disallow-host-namespaces --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/disallow-host-namespaces
```

`tests/disallow-host-namespaces/violating.yaml` contains resources the policy must reject, and `tests/disallow-host-namespaces/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
