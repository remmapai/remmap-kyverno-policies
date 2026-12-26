# Require runAsNonRoot

Containers that run as UID 0 can more easily lead to node compromise if isolation fails. This policy requires runAsNonRoot to be true at the Pod level or on every container, and rejects any Pod or container that explicitly sets runAsUser to 0.

| Field | Value |
|---|---|
| Policy | `require-run-as-nonroot` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Pod Security Standards (Restricted) |
| Severity | medium |
| Subject | Pod |
| Default action | Audit |
| Rules | `run-as-non-root`, `run-as-non-root-user` |

## Standards mapping

- Pod Security Standards: Restricted

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.2.0/require-run-as-nonroot/require-run-as-nonroot.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy require-run-as-nonroot --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/require-run-as-nonroot
```

`tests/require-run-as-nonroot/violating.yaml` contains resources the policy must reject, and `tests/require-run-as-nonroot/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
