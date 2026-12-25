# Disallow Privileged Containers

Privileged containers disable most container isolation and effectively grant host-level access. This policy rejects Pods in which any container, init container, or ephemeral container sets securityContext.privileged to true.

| Field | Value |
|---|---|
| Policy | `disallow-privileged-containers` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Pod Security Standards (Baseline) |
| Severity | medium |
| Subject | Pod |
| Default action | Audit |
| Rules | `privileged-containers` |

## Standards mapping

- Pod Security Standards: Baseline
- CIS Kubernetes Benchmark: minimize admission of privileged containers

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.1.0/disallow-privileged-containers/disallow-privileged-containers.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy disallow-privileged-containers --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/disallow-privileged-containers
```

`tests/disallow-privileged-containers/violating.yaml` contains resources the policy must reject, and `tests/disallow-privileged-containers/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
