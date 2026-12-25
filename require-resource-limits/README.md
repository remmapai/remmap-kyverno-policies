# Require CPU and Memory Limits

Without resource limits a single container can exhaust node memory or CPU and degrade other workloads. This policy requires resources.limits.memory and resources.limits.cpu to be set on every container and init container. Ephemeral debug containers are exempt.

| Field | Value |
|---|---|
| Policy | `require-resource-limits` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Best Practices |
| Severity | medium |
| Subject | Pod |
| Default action | Audit |
| Rules | `require-cpu-memory-limits` |

## Standards mapping

- Best practice: resource governance

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.1.0/require-resource-limits/require-resource-limits.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy require-resource-limits --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/require-resource-limits
```

`tests/require-resource-limits/violating.yaml` contains resources the policy must reject, and `tests/require-resource-limits/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
