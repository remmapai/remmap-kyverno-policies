# Disallow hostPath Volumes

hostPath volumes expose files from the node filesystem to a Pod and are a common path to privilege escalation. This policy rejects Pods that declare any hostPath volume.

| Field | Value |
|---|---|
| Policy | `disallow-host-path` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Pod Security Standards (Baseline) |
| Severity | medium |
| Subject | Pod, Volume |
| Default action | Audit |
| Rules | `host-path` |

## Standards mapping

- Pod Security Standards: Baseline

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.2.0/disallow-host-path/disallow-host-path.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy disallow-host-path --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/disallow-host-path
```

`tests/disallow-host-path/violating.yaml` contains resources the policy must reject, and `tests/disallow-host-path/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
